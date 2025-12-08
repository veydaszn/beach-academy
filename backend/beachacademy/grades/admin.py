from django.contrib import admin
from .models import ExamType, Grade, ResultSlip

@admin.register(ExamType)
class ExamTypeAdmin(admin.ModelAdmin):
    list_display = ['name', 'weight', 'created_at']

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['student', 'subject', 'exam_type', 'marks', 'grade', 'created_at']
    list_filter = ['exam_type', 'grade', 'created_at']
    search_fields = ['student__user__first_name', 'subject__name']

@admin.register(ResultSlip)
class ResultSlipAdmin(admin.ModelAdmin):
    list_display = ['student', 'term', 'year', 'average_score', 'class_position']
    list_filter = ['term', 'year', 'class_assigned']
    search_fields = ['student__user__first_name']
    readonly_fields = ['generated_at']
