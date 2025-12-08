from django.db import models
from django.contrib.auth import get_user_model
from students.models import Student
from classes.models import Subject, Class

User = get_user_model()

class ExamType(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)
    weight = models.DecimalField(max_digits=5, decimal_places=2, default=1.0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    exam_type = models.ForeignKey(ExamType, on_delete=models.CASCADE)
    marks = models.DecimalField(max_digits=5, decimal_places=2)
    total_marks = models.DecimalField(max_digits=5, decimal_places=2, default=100)
    grade = models.CharField(max_length=2, blank=True)  # A, B, C, etc
    remarks = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['student', 'subject', 'exam_type']

    def save(self, *args, **kwargs):
        # Calculate grade based on marks
        percentage = (self.marks / self.total_marks) * 100
        if percentage >= 90:
            self.grade = 'A'
        elif percentage >= 80:
            self.grade = 'B'
        elif percentage >= 70:
            self.grade = 'C'
        elif percentage >= 60:
            self.grade = 'D'
        else:
            self.grade = 'F'
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.subject.name} ({self.exam_type.name})"

class ResultSlip(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='result_slip')
    class_assigned = models.ForeignKey(Class, on_delete=models.CASCADE)
    term = models.CharField(max_length=50)
    year = models.IntegerField()
    average_score = models.DecimalField(max_digits=5, decimal_places=2)
    class_position = models.IntegerField()
    remarks = models.TextField(blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-generated_at']
        unique_together = ['student', 'term', 'year']

    def __str__(self):
        return f"{self.student.user.get_full_name()} - {self.term} {self.year}"
