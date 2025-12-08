from rest_framework import serializers
from .models import Student
from accounts.serializers import UserSerializer

class StudentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'user', 'enrollment_number', 'class_assigned', 'date_of_admission',
                  'parent', 'emergency_contact', 'photo', 'is_active', 'academic_history', 'created_at']
        read_only_fields = ['id', 'date_of_admission', 'created_at']

class StudentCreateUpdateSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField()

    class Meta:
        model = Student
        fields = ['user_id', 'enrollment_number', 'class_assigned', 'parent', 
                  'emergency_contact', 'photo', 'is_active', 'academic_history']

class StudentListSerializer(serializers.ModelSerializer):
    user = serializers.SerializerMethodField()
    class_name = serializers.CharField(source='class_assigned.name', read_only=True)
    
    class Meta:
        model = Student
        fields = ['id', 'user', 'enrollment_number', 'class_name', 'is_active', 'created_at']

    def get_user(self, obj):
        return {
            'id': obj.user.id,
            'first_name': obj.user.first_name,
            'last_name': obj.user.last_name,
            'email': obj.user.email
        }
