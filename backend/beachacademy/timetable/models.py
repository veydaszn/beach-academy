from django.db import models
from django.contrib.auth import get_user_model
from classes.models import Class, Subject

User = get_user_model()

class Period(models.Model):
    class_assigned = models.ForeignKey(Class, on_delete=models.CASCADE, related_name='periods')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    teacher = models.ForeignKey(User, on_delete=models.SET_NULL, null=True,
                               limit_choices_to={'role': 'teacher'})
    day_of_week = models.IntegerField(choices=[(i, ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'][i]) 
                                               for i in range(7)])
    start_time = models.TimeField()
    end_time = models.TimeField()
    room_number = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['day_of_week', 'start_time']
        unique_together = ['class_assigned', 'day_of_week', 'start_time']

    def __str__(self):
        days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
        return f"{self.class_assigned.name} - {days[self.day_of_week]} {self.start_time}"

class TeacherTimetable(models.Model):
    teacher = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_timetable',
                                   limit_choices_to={'role': 'teacher'})
    periods = models.ManyToManyField(Period, related_name='teacher_timetables')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['teacher__first_name']

    def __str__(self):
        return f"Timetable - {self.teacher.get_full_name()}"

    @property
    def total_hours(self):
        from datetime import datetime
        total_minutes = 0
        for period in self.periods.all():
            start = datetime.combine(datetime.today(), period.start_time)
            end = datetime.combine(datetime.today(), period.end_time)
            total_minutes += (end - start).seconds // 60
        return round(total_minutes / 60, 2)
