from django.urls import path
from .views import admin_dashboard, student_dashboard, teacher_dashboard, parent_dashboard

urlpatterns = [
    path('admin/', admin_dashboard, name='admin_dashboard'),
    path('student/', student_dashboard, name='student_dashboard'),
    path('teacher/', teacher_dashboard, name='teacher_dashboard'),
    path('parent/', parent_dashboard, name='parent_dashboard'),
]
