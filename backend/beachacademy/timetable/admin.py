from django.contrib import admin
from .models import Period, TeacherTimetable

@admin.register(Period)
class PeriodAdmin(admin.ModelAdmin):
    list_display = ['class_assigned', 'subject', 'teacher', 'day_of_week', 'start_time', 'end_time']
    list_filter = ['day_of_week', 'class_assigned']
    search_fields = ['teacher__first_name', 'class_assigned__name']

@admin.register(TeacherTimetable)
class TeacherTimetableAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'total_hours', 'created_at']
    search_fields = ['teacher__first_name']
    filter_horizontal = ['periods']
