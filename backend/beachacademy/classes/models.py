from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()

class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})"

class Class(models.Model):
    name = models.CharField(max_length=100)
    level = models.CharField(max_length=50)  # e.g., "Primary 1", "Form 1"
    class_teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, 
                                     blank=True, related_name='classes_taught', 
                                     limit_choices_to={'role': 'teacher'})
    subjects = models.ManyToManyField(Subject, related_name='classes')
    capacity = models.IntegerField(default=40)
    year = models.IntegerField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['level', 'name']
        unique_together = ['name', 'year']

    def __str__(self):
        return f"{self.name} ({self.year})"

    @property
    def current_enrollment(self):
        from students.models import Student
        return Student.objects.filter(class_assigned=self).count()

class TeacherSubject(models.Model):
    teacher = models.ForeignKey(User, on_delete=models.CASCADE, related_name='teacher_subjects',
                               limit_choices_to={'role': 'teacher'})
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    class_assigned = models.ForeignKey(Class, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['teacher', 'subject', 'class_assigned']
        ordering = ['class_assigned', 'subject']

    def __str__(self):
        return f"{self.teacher.get_full_name()} - {self.subject.name} ({self.class_assigned.name})"
