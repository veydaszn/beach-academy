from rest_framework import serializers
from .models import Parent
from accounts.serializers import UserSerializer

class ParentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    children_count = serializers.IntegerField(read_only=True)
    children = serializers.SerializerMethodField()

    class Meta:
        model = Parent
        fields = ['id', 'user', 'relationship', 'occupation', 'workplace', 
                  'is_active', 'children_count', 'children', 'created_at']
        read_only_fields = ['id', 'created_at']

    def get_children(self, obj):
        from students.models import Student
        from students.serializers import StudentListSerializer
        children = Student.objects.filter(parent=obj.user)
        return StudentListSerializer(children, many=True).data

class ParentCreateUpdateSerializer(serializers.ModelSerializer):
    user_id = serializers.IntegerField()

    class Meta:
        model = Parent
        fields = ['user_id', 'relationship', 'occupation', 'workplace', 'is_active']
