from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Student
from .serializers import StudentSerializer, StudentCreateUpdateSerializer, StudentListSerializer
from accounts.models import User

class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['class_assigned', 'is_active', 'parent']
    search_fields = ['user__first_name', 'user__last_name', 'enrollment_number', 'user__email']
    ordering_fields = ['created_at', 'user__first_name']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return StudentCreateUpdateSerializer
        elif self.action == 'list':
            return StudentListSerializer
        return StudentSerializer

    def check_permissions(self, request):
        """Allow read access for parents and teachers to relevant students"""
        if request.method == 'GET' and request.user.role in ['parent', 'teacher']:
            return
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=False, methods=['get'])
    def by_class(self, request):
        """Get students by class"""
        class_id = request.query_params.get('class_id')
        if class_id:
            students = Student.objects.filter(class_assigned_id=class_id)
            serializer = self.get_serializer(students, many=True)
            return Response(serializer.data)
        return Response({'error': 'class_id parameter required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def by_parent(self, request):
        """Get students linked to parent"""
        parent_id = request.query_params.get('parent_id')
        if parent_id:
            students = Student.objects.filter(parent_id=parent_id)
            serializer = self.get_serializer(students, many=True)
            return Response(serializer.data)
        return Response({'error': 'parent_id parameter required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=True, methods=['post'])
    def link_parent(self, request, pk=None):
        """Link a parent to a student"""
        student = self.get_object()
        parent_id = request.data.get('parent_id')
        try:
            parent = User.objects.get(id=parent_id, role='parent')
            student.parent = parent
            student.save()
            return Response({'message': 'Parent linked successfully'})
        except User.DoesNotExist:
            return Response({'error': 'Parent not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=True, methods=['post'])
    def update_academic_history(self, request, pk=None):
        """Update student academic history"""
        student = self.get_object()
        history = request.data.get('history', {})
        student.academic_history = history
        student.save()
        return Response({'message': 'Academic history updated'})
