from django.contrib import admin
from .models import Student

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['user', 'enrollment_number', 'class_assigned', 'parent', 'is_active', 'created_at']
    list_filter = ['is_active', 'class_assigned', 'created_at']
    search_fields = ['user__first_name', 'user__last_name', 'enrollment_number']
    readonly_fields = ['created_at', 'updated_at']
