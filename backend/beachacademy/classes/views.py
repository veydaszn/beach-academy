from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Subject, Class, TeacherSubject
from .serializers import (
    SubjectSerializer, 
    ClassSerializer, 
    ClassDetailSerializer,
    TeacherSubjectSerializer
)

class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer
    permission_classes = [IsAuthenticated]
    search_fields = ['name', 'code']
    ordering_fields = ['name', 'created_at']
    ordering = ['name']

    def check_permissions(self, request):
        """Only admins can create/edit subjects"""
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

class ClassViewSet(viewsets.ModelViewSet):
    queryset = Class.objects.all()
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['is_active', 'year', 'level']
    search_fields = ['name', 'level']
    ordering_fields = ['name', 'level', 'created_at']
    ordering = ['level', 'name']

    def get_serializer_class(self):
        if self.action == 'retrieve':
            return ClassDetailSerializer
        return ClassSerializer

    def check_permissions(self, request):
        """Only admins can create/edit classes"""
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=True, methods=['post'])
    def assign_teacher(self, request, pk=None):
        """Assign class teacher"""
        class_obj = self.get_object()
        teacher_id = request.data.get('teacher_id')
        if not teacher_id:
            return Response({'error': 'teacher_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        from django.contrib.auth import get_user_model
        User = get_user_model()
        try:
            teacher = User.objects.get(id=teacher_id, role='teacher')
            class_obj.class_teacher = teacher
            class_obj.save()
            return Response(ClassDetailSerializer(class_obj).data)
        except User.DoesNotExist:
            return Response({'error': 'Teacher not found'}, status=status.HTTP_404_NOT_FOUND)

    @action(detail=False, methods=['get'])
    def by_level(self, request):
        """Get classes by level"""
        level = request.query_params.get('level')
        if level:
            classes = Class.objects.filter(level=level)
            serializer = self.get_serializer(classes, many=True)
            return Response(serializer.data)
        return Response({'error': 'level parameter required'}, status=status.HTTP_400_BAD_REQUEST)

class TeacherSubjectViewSet(viewsets.ModelViewSet):
    queryset = TeacherSubject.objects.all()
    serializer_class = TeacherSubjectSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['teacher', 'subject', 'class_assigned']

    def check_permissions(self, request):
        """Only admins can manage teacher-subject assignments"""
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=False, methods=['get'])
    def by_teacher(self, request):
        """Get subjects taught by a teacher"""
        teacher_id = request.query_params.get('teacher_id')
        if teacher_id:
            assignments = TeacherSubject.objects.filter(teacher_id=teacher_id)
            serializer = self.get_serializer(assignments, many=True)
            return Response(serializer.data)
        return Response({'error': 'teacher_id parameter required'}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['get'])
    def by_class(self, request):
        """Get all teachers and subjects for a class"""
        class_id = request.query_params.get('class_id')
        if class_id:
            assignments = TeacherSubject.objects.filter(class_assigned_id=class_id)
            serializer = self.get_serializer(assignments, many=True)
            return Response(serializer.data)
        return Response({'error': 'class_id parameter required'}, status=status.HTTP_400_BAD_REQUEST)
