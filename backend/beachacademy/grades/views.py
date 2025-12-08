from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from decimal import Decimal

from .models import Grade, ExamType, ResultSlip
from .serializers import GradeSerializer, ExamTypeSerializer, ResultSlipSerializer
from students.models import Student

class ExamTypeViewSet(viewsets.ModelViewSet):
    queryset = ExamType.objects.all()
    serializer_class = ExamTypeSerializer
    permission_classes = [IsAuthenticated]

    def check_permissions(self, request):
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

class GradeViewSet(viewsets.ModelViewSet):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['student', 'subject', 'exam_type', 'grade']
    search_fields = ['student__user__first_name', 'student__enrollment_number']
    ordering_fields = ['marks', 'created_at']
    ordering = ['-created_at']

    def check_permissions(self, request):
        if request.method in ['POST', 'PUT', 'PATCH'] and request.user.role != 'teacher':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=False, methods=['get'])
    def student_grades(self, request):
        """Get all grades for a student"""
        student_id = request.query_params.get('student_id')
        if not student_id:
            return Response({'error': 'student_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        grades = Grade.objects.filter(student_id=student_id)
        serializer = self.get_serializer(grades, many=True)
        
        average = sum([g.marks for g in grades]) / max(1, grades.count())
        return Response({
            'average': float(average),
            'total_subjects': grades.values('subject').distinct().count(),
            'grades': serializer.data
        })

    @action(detail=False, methods=['get'])
    def class_ranking(self, request):
        """Get class ranking"""
        class_id = request.query_params.get('class_id')
        exam_type_id = request.query_params.get('exam_type_id')
        
        if not class_id:
            return Response({'error': 'class_id required'}, status=status.HTTP_400_BAD_REQUEST)
        
        students = Student.objects.filter(class_assigned_id=class_id)
        rankings = []
        
        for student in students:
            if exam_type_id:
                grades = Grade.objects.filter(student=student, exam_type_id=exam_type_id)
            else:
                grades = Grade.objects.filter(student=student)
            
            if grades.count() > 0:
                average = sum([g.marks for g in grades]) / grades.count()
                rankings.append({
                    'student_name': student.user.get_full_name(),
                    'enrollment_number': student.enrollment_number,
                    'average_score': float(average),
                    'total_subjects': grades.values('subject').distinct().count()
                })
        
        rankings.sort(key=lambda x: x['average_score'], reverse=True)
        for i, ranking in enumerate(rankings, 1):
            ranking['position'] = i
        
        return Response(rankings)

class ResultSlipViewSet(viewsets.ModelViewSet):
    queryset = ResultSlip.objects.all()
    serializer_class = ResultSlipSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, OrderingFilter]
    filterset_fields = ['student', 'class_assigned', 'term', 'year']
    ordering_fields = ['class_position', 'average_score']
    ordering = ['class_position']

    def check_permissions(self, request):
        if request.method in ['POST', 'PUT', 'PATCH', 'DELETE'] and request.user.role != 'admin':
            self.permission_denied(request)
        super().check_permissions(request)

    @action(detail=False, methods=['post'])
    def generate_result_slips(self, request):
        """Generate result slips for a class"""
        class_id = request.data.get('class_id')
        term = request.data.get('term')
        year = request.data.get('year')
        
        if not all([class_id, term, year]):
            return Response({'error': 'class_id, term, and year required'}, 
                          status=status.HTTP_400_BAD_REQUEST)
        
        from classes.models import Class
        class_obj = Class.objects.get(id=class_id)
        students = Student.objects.filter(class_assigned=class_obj)
        
        result_slips = []
        for student in students:
            grades = Grade.objects.filter(student=student)
            if grades.count() > 0:
                average_score = sum([g.marks for g in grades]) / grades.count()
                
                result_slip, created = ResultSlip.objects.update_or_create(
                    student=student,
                    term=term,
                    year=year,
                    defaults={
                        'class_assigned': class_obj,
                        'average_score': average_score,
                        'class_position': 0,
                        'remarks': ''
                    }
                )
                result_slips.append(result_slip)
        
        # Update positions
        result_slips.sort(key=lambda x: x.average_score, reverse=True)
        for i, slip in enumerate(result_slips, 1):
            slip.class_position = i
            slip.save()
        
        return Response({
            'message': f'Generated {len(result_slips)} result slips',
            'class': class_obj.name,
            'term': term,
            'year': year
        })
