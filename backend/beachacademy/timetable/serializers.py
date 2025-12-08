from rest_framework import serializers
from .models import Period, TeacherTimetable

class PeriodSerializer(serializers.ModelSerializer):
    class_name = serializers.CharField(source='class_assigned.name', read_only=True)
    subject_name = serializers.CharField(source='subject.name', read_only=True)
    teacher_name = serializers.CharField(source='teacher.get_full_name', read_only=True)
    day_name = serializers.SerializerMethodField()

    class Meta:
        model = Period
        fields = ['id', 'class_assigned', 'class_name', 'subject', 'subject_name', 
                  'teacher', 'teacher_name', 'day_of_week', 'day_name', 'start_time', 'end_time', 'room_number', 'created_at']
        read_only_fields = ['id', 'created_at']

    def get_day_name(self, obj):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        return days[obj.day_of_week]

class TeacherTimetableSerializer(serializers.ModelSerializer):
    teacher_name = serializers.CharField(source='teacher.get_full_name', read_only=True)
    periods = PeriodSerializer(many=True, read_only=True)
    total_hours = serializers.FloatField(read_only=True)

    class Meta:
        model = TeacherTimetable
        fields = ['id', 'teacher', 'teacher_name', 'periods', 'total_hours', 'created_at']
        read_only_fields = ['id', 'created_at']

class ClassTimetableSerializer(serializers.Serializer):
    class_name = serializers.CharField()
    class_id = serializers.IntegerField()
    periods = PeriodSerializer(many=True)
