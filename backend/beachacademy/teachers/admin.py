from django.contrib import admin
from .models import Teacher

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['user', 'employee_id', 'qualification', 'experience_years', 'is_active']
    list_filter = ['is_active', 'join_date']
    search_fields = ['user__first_name', 'user__last_name', 'employee_id']
    readonly_fields = ['join_date', 'created_at']
