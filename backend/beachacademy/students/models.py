from django.db import models
from django.contrib.auth import get_user_model
from classes.models import Class

User = get_user_model()

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student')
    enrollment_number = models.CharField(max_length=50, unique=True)
    class_assigned = models.ForeignKey(Class, on_delete=models.SET_NULL, null=True, blank=True, related_name='students')
    date_of_admission = models.DateField(auto_now_add=True)
    parent = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, 
                               related_name='children', limit_choices_to={'role': 'parent'})
    emergency_contact = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='students/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    academic_history = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['user__first_name']

    def __str__(self):
        return f"{self.user.get_full_name()} - {self.enrollment_number}"
