from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import OrderingFilter
from datetime import datetime, timedelta

from .models import Attendance
from .serializers import AttendanceSerializer, BulkAttendanceSerializer
from students.models import Student
from classes.models import Class

class AttendanceViewSet(viewsets.ModelViewSet):
    queryset = Attendance.objects.all()
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['student', 'class_assigned', 'date', 'status', 'marked_by']
    ordering_fields = ['date', 'created_at']
    ordering = ['-date']

    def check_permissions(self, request):
        if request.method == 'POST' and request.user.role != 'teacher':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=False, methods=['post'])
    def bulk_mark(self, request):
        """Mark attendance for entire class"""
        if request.user.role != 'teacher':
            return Response({'error': 'Only teachers can mark attendance'},
                          status=status.HTTP_403_FORBIDDEN)
        
        serializer = BulkAttendanceSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        data = serializer.validated_data
        class_obj = Class.objects.get(id=data['class_id'])
        students = Student.objects.filter(class_assigned=class_obj)
        
        created_count = 0
        for att in data['attendance']:
            student_id = att.get('student_id')
            status_val = att.get('status')
            remarks = att.get('remarks', '')
            
            attendance, created = Attendance.objects.update_or_create(
                student_id=student_id,
                date=data['date'],
                defaults={
                    'class_assigned': class_obj,
                    'status': status_val,
                    'marked_by': request.user,
                    'remarks': remarks
                }
            )
            if created:
                created_count += 1
        
        return Response({
            'message': f'Attendance marked for {created_count} students',
            'class': class_obj.name,
            'date': data['date']
        })

    @action(detail=False, methods=['get'])
    def student_history(self, request):
        """Get attendance history for a student"""
        student_id = request.query_params.get('student_id')
        days = int(request.query_params.get('days', 30))
        
        if not student_id:
            return Response({'error': 'student_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        start_date = datetime.now().date() - timedelta(days=days)
        attendance = Attendance.objects.filter(
            student_id=student_id,
            date__gte=start_date
        )
        serializer = self.get_serializer(attendance, many=True)
        
        stats = {
            'present': attendance.filter(status='present').count(),
            'absent': attendance.filter(status='absent').count(),
            'late': attendance.filter(status='late').count(),
            'excused': attendance.filter(status='excused').count(),
            'total': attendance.count(),
            'attendance_percentage': round((attendance.filter(status='present').count() / max(1, attendance.count())) * 100, 2)
        }
        
        return Response({'stats': stats, 'records': serializer.data})

    @action(detail=False, methods=['get'])
    def class_report(self, request):
        """Get attendance report for a class"""
        class_id = request.query_params.get('class_id')
        date_val = request.query_params.get('date')
        
        if not class_id or not date_val:
            return Response({'error': 'class_id and date required'}, status=status.HTTP_400_BAD_REQUEST)
        
        attendance = Attendance.objects.filter(class_assigned_id=class_id, date=date_val)
        serializer = self.get_serializer(attendance, many=True)
        return Response(serializer.data)
