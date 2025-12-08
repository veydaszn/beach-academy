from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Parent
from .serializers import ParentSerializer, ParentCreateUpdateSerializer

class ParentViewSet(viewsets.ModelViewSet):
    queryset = Parent.objects.all()
    serializer_class = ParentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['is_active', 'relationship']
    search_fields = ['user__first_name', 'user__last_name', 'user__email']
    ordering_fields = ['user__first_name', 'created_at']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return ParentCreateUpdateSerializer
        return ParentSerializer

    def check_permissions(self, request):
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=False, methods=['get'])
    def my_children(self, request):
        """Get my children (for parents)"""
        if request.user.role != 'parent':
            return Response({'error': 'Only parents can access this'}, status=status.HTTP_403_FORBIDDEN)
        from students.models import Student
        from students.serializers import StudentSerializer
        children = Student.objects.filter(parent=request.user)
        serializer = StudentSerializer(children, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def my_children_attendance(self, request):
        """Get attendance for all my children"""
        if request.user.role != 'parent':
            return Response({'error': 'Only parents can access this'}, status=status.HTTP_403_FORBIDDEN)
        from students.models import Student
        from attendance.models import Attendance
        children = Student.objects.filter(parent=request.user)
        attendance_data = {}
        for child in children:
            attendance = Attendance.objects.filter(student=child)
            attendance_data[child.id] = {
                'student': child.user.get_full_name(),
                'present_count': attendance.filter(status='present').count(),
                'absent_count': attendance.filter(status='absent').count(),
                'total_records': attendance.count()
            }
        return Response(attendance_data)

    @action(detail=False, methods=['get'])
    def my_children_grades(self, request):
        """Get grades for all my children"""
        if request.user.role != 'parent':
            return Response({'error': 'Only parents can access this'}, status=status.HTTP_403_FORBIDDEN)
        from students.models import Student
        from grades.models import Grade
        children = Student.objects.filter(parent=request.user)
        grades_data = {}
        for child in children:
            grades = Grade.objects.filter(student=child)
            grades_data[child.id] = {
                'student': child.user.get_full_name(),
                'average_score': sum([g.marks for g in grades]) / max(1, grades.count()),
                'total_exams': grades.count()
            }
        return Response(grades_data)

    @action(detail=False, methods=['get'])
    def my_children_fees(self, request):
        """Get fees for all my children"""
        if request.user.role != 'parent':
            return Response({'error': 'Only parents can access this'}, status=status.HTTP_403_FORBIDDEN)
        from students.models import Student
        from fees.models import StudentFee
        children = Student.objects.filter(parent=request.user)
        fees_data = {}
        for child in children:
            fees = StudentFee.objects.filter(student=child)
            total_amount = sum([f.amount for f in fees])
            paid_amount = sum([f.amount_paid for f in fees])
            fees_data[child.id] = {
                'student': child.user.get_full_name(),
                'total_fees': total_amount,
                'amount_paid': paid_amount,
                'outstanding': total_amount - paid_amount
            }
        return Response(fees_data)
