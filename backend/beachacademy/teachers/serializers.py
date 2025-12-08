from rest_framework import serializers
from .models import Teacher
from accounts.serializers import UserSerializer

class TeacherSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    classes_taught = serializers.SerializerMethodField()

    class Meta:
        model = Teacher
        fields = ['id', 'user', 'employee_id', 'qualification', 'experience_years',
                  'join_date', 'specialization', 'bio', 'is_active', 'classes_taught', 'created_at']
        read_only_fields = ['id', 'join_date', 'created_at']

    def get_classes_taught(self, obj):
        from classes.models import Class
        classes = Class.objects.filter(class_teacher=obj.user)
        return [{'id': c.id, 'name': c.name, 'level': c.level} for c in classes]

class TeacherCreateUpdateSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField()

    class Meta:
        model = Teacher
        fields = ['user_id', 'employee_id', 'qualification', 'experience_years', 
                  'specialization', 'bio', 'is_active']
