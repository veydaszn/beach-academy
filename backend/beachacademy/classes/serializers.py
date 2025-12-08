from rest_framework import serializers
from .models import Subject, Class, TeacherSubject
from accounts.serializers import UserSerializer

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['id', 'name', 'code', 'description', 'created_at']
        read_only_fields = ['id', 'created_at']

class TeacherSubjectSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.get_full_name', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    class_name = serializers.CharField(source='class_assigned.name', read_only=True)

    class Meta:
        model = TeacherSubject
        fields = ['id', 'teacher', 'teacher_name', 'subject', 'subject_name', 
                  'class_assigned', 'class_name', 'created_at']
        read_only_fields = ['id', 'created_at']

class ClassSerializer(serializers.ModelSerializer):
    class_teacher = UserSerializer(read_only=True)
    subjects = SubjectSerializer(many=True, read_only=True)
    current_enrollment = serializers.IntegerField(read_only=True)
    subject_ids = serializers.PrimaryKeyRelatedField(
        queryset=Subject.objects.all(),
        many=True,
        write_only=True,
        source='subjects'
    )

    class Meta:
        model = Class
        fields = ['id', 'name', 'level', 'class_teacher', 'subjects', 'subject_ids', 
                  'capacity', 'year', 'is_active', 'current_enrollment', 'created_at']
        read_only_fields = ['id', 'created_at', 'current_enrollment']

class ClassDetailSerializer(serializers.ModelSerializer):
    class_teacher = UserSerializer(read_only=True)
    subjects = SubjectSerializer(many=True, read_only=True)
    teacher_subjects = TeacherSubjectSerializer(many=True, read_only=True)
    current_enrollment = serializers.IntegerField(read_only=True)

    class Meta:
        model = Class
        fields = ['id', 'name', 'level', 'class_teacher', 'subjects', 'teacher_subjects',
                  'capacity', 'year', 'is_active', 'current_enrollment', 'created_at']
        read_only_fields = ['id', 'created_at', 'current_enrollment']
