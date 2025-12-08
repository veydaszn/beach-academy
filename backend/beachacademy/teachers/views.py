from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter

from .models import Teacher
from .serializers import TeacherSerializer, TeacherCreateUpdateSerializer

class TeacherViewSet(viewsets.ModelViewSet):
    queryset = Teacher.objects.all()
    serializer_class = TeacherSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['is_active']
    search_fields = ['user__first_name', 'user__last_name', 'employee_id', 'specialization']
    ordering_fields = ['user__first_name', 'created_at']
    ordering = ['-created_at']

    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return TeacherCreateUpdateSerializer
        return TeacherSerializer

    def check_permissions(self, request):
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=True, methods=['get'])
    def subjects(self, request, pk=None):
        """Get subjects taught by a teacher"""
        from classes.models import TeacherSubject
        teacher = self.get_object()
        assignments = TeacherSubject.objects.filter(teacher=teacher.user)
        from classes.serializers import TeacherSubjectSerializer
        serializer = TeacherSubjectSerializer(assignments, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_specialization(self, request):
        """Get teachers by specialization"""
        spec = request.query_params.get('specialization')
        if spec:
            teachers = Teacher.objects.filter(specialization__icontains=spec)
            serializer = self.get_serializer(teachers, many=True)
            return Response(serializer.data)
        return Response({'error': 'specialization parameter required'}, status=status.HTTP_400_BAD_REQUEST)
