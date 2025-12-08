from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ['student', 'date', 'status', 'marked_by', 'created_at']
    list_filter = ['status', 'date', 'class_assigned']
    search_fields = ['student__user__first_name', 'student__enrollment_number']
    readonly_fields = ['created_at', 'updated_at']
