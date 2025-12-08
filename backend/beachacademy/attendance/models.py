from django.db import models
from django.contrib.auth import get_user_model
from students.models import Student
from classes.models import Class
from datetime import date

User = get_user_model()

class Attendance(models.Model):
    STATUS_CHOICES = (
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
        ('excused', 'Excused'),
    )
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_records')
    class_assigned = models.ForeignKey(Class, on_delete=models.CASCADE)
    date = models.DateField(default=date.today)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES)
    marked_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                                  related_name='marked_attendance',
                                  limit_choices_to={'role': 'teacher'})
    remarks = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-date']
        unique_together = ['student', 'date']

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.date} ({self.status})"
