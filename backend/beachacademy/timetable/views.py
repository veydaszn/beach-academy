from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend

from .models import Period, TeacherTimetable
from .serializers import PeriodSerializer, TeacherTimetableSerializer, ClassTimetableSerializer

class PeriodViewSet(viewsets.ModelViewSet):
    queryset = Period.objects.all()
    serializer_class = PeriodSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['class_assigned', 'teacher', 'day_of_week']

    def check_permissions(self, request):
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=False, methods=['get'])
    def class_timetable(self, request):
        """Get timetable for a class"""
        class_id = request.query_params.get('class_id')
        if not class_id:
            return Response({'error': 'class_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        from classes.models import Class
        class_obj = Class.objects.get(id=class_id)
        periods = Period.objects.filter(class_assigned=class_obj).order_by('day_of_week', 'start_time')
        
        timetable_data = {}
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        for day_num, day_name in enumerate(days):
            day_periods = periods.filter(day_of_week=day_num)
            timetable_data[day_name] = PeriodSerializer(day_periods, many=True).data
        
        return Response({
            'class': class_obj.name,
            'timetable': timetable_data
        })

    @action(detail=False, methods=['post'])
    def check_conflicts(self, request):
        """Check for teacher schedule conflicts"""
        periods = Period.objects.all()
        conflicts = []
        
        teachers = {}
        for period in periods:
            teacher_id = period.teacher_id
            if teacher_id not in teachers:
                teachers[teacher_id] = []
            teachers[teacher_id].append(period)
        
        for teacher_id, teacher_periods in teachers.items():
            for i, p1 in enumerate(teacher_periods):
                for p2 in teacher_periods[i+1:]:
                    if p1.day_of_week == p2.day_of_week:
                        if not (p1.end_time <= p2.start_time or p2.end_time <= p1.start_time):
                            conflicts.append({
                                'teacher': p1.teacher.get_full_name(),
                                'conflict_times': f"{p1.start_time}-{p1.end_time} vs {p2.start_time}-{p2.end_time}",
                                'class_1': p1.class_assigned.name,
                                'class_2': p2.class_assigned.name
                            })
        
        return Response({'conflicts': conflicts, 'total_conflicts': len(conflicts)})

class TeacherTimetableViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = TeacherTimetable.objects.all()
    serializer_class = TeacherTimetableSerializer
    permission_classes = [IsAuthenticated]

    @action(detail=False, methods=['get'])
    def my_timetable(self, request):
        """Get current teacher's timetable"""
        if request.user.role != 'teacher':
            return Response({'error': 'Only teachers can access this'}, status=status.HTTP_403_FORBIDDEN)
        
        try:
            timetable = TeacherTimetable.objects.get(teacher=request.user)
            serializer = self.get_serializer(timetable)
            return Response(serializer.data)
        except TeacherTimetable.DoesNotExist:
            return Response({'error': 'Timetable not found'}, status=status.HTTP_404_NOT_FOUND)
