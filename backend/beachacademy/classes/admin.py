from django.contrib import admin
from .models import Subject, Class, TeacherSubject

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'created_at']
    search_fields = ['name', 'code']

@admin.register(Class)
class ClassAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'class_teacher', 'year', 'is_active']
    list_filter = ['is_active', 'level', 'year']
    search_fields = ['name', 'level']
    filter_horizontal = ['subjects']

@admin.register(TeacherSubject)
class TeacherSubjectAdmin(admin.ModelAdmin):
    list_display = ['teacher', 'subject', 'class_assigned']
    list_filter = ['subject', 'class_assigned']
    search_fields = ['teacher__first_name', 'subject__name']
