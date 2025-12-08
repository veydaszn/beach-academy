from rest_framework import serializers
from .models import Grade, ExamType, ResultSlip

class ExamTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamType
        fields = ['id', 'name', 'description', 'weight', 'created_at']
        read_only_fields = ['id', 'created_at']

class GradeSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.user.get_full_name', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    exam_name = serializers.CharField(source='exam_type.name', read_only=True)

    class Meta:
        model = Grade
        fields = ['id', 'student', 'student_name', 'subject', 'subject_name', 
                  'exam_type', 'exam_name', 'marks', 'total_marks', 'grade', 'remarks', 'created_at']
        read_only_fields = ['id', 'grade', 'created_at']

class ResultSlipSerializer(serializers.ModelSerializer):
    student_name = serializers.CharField(source='student.user.get_full_name', read_only=True)
    class_name = serializers.CharField(source='class_assigned.name', read_only=True)
    grades = serializers.SerializerMethodField()

    class Meta:
        model = ResultSlip
        fields = ['id', 'student', 'student_name', 'class_assigned', 'class_name',
                  'term', 'year', 'average_score', 'class_position', 'remarks', 'grades', 'generated_at']
        read_only_fields = ['id', 'generated_at']

    def get_grades(self, obj):
        grades = Grade.objects.filter(student=obj.student)
        return GradeSerializer(grades, many=True).data
