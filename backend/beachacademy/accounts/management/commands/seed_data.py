from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from students.models import Student
from teachers.models import Teacher
from parents.models import Parent
from classes.models import Class, Subject, TeacherSubject
from attendance.models import Attendance
from grades.models import ExamType, Grade
from fees.models import FeeStructure, StudentFee
from timetable.models import Period, TeacherTimetable
from announcements.models import Announcement
from datetime import datetime, timedelta, date
from decimal import Decimal

User = get_user_model()

class Command(BaseCommand):
    help = 'Seed database with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Starting data seeding...')
        
        # Create admin user
        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@example.com', 'admin123', role='admin')
            self.stdout.write(self.style.SUCCESS('Created admin user'))
        
        # Create subjects
        subjects_data = [
            ('Math', 'MATH'),
            ('English', 'ENG'),
            ('Science', 'SCI'),
            ('History', 'HIST'),
            ('Geography', 'GEO'),
        ]
        
        subjects = {}
        for name, code in subjects_data:
            subject, created = Subject.objects.get_or_create(name=name, code=code)
            subjects[name] = subject
            if created:
                self.stdout.write(f'Created subject: {name}')
        
        # Create classes
        classes_data = [
            ('Primary 1', 'Primary 1', 2024),
            ('Primary 2', 'Primary 2', 2024),
            ('Form 1', 'Form 1', 2024),
        ]
        
        classes = {}
        for name, level, year in classes_data:
            cls, created = Class.objects.get_or_create(
                name=name,
                level=level,
                year=year,
                capacity=40
            )
            classes[name] = cls
            if created:
                # Add subjects to class
                cls.subjects.set([subjects['Math'], subjects['English'], subjects['Science']])
                self.stdout.write(f'Created class: {name}')
        
        # Create teachers
        for i in range(3):
            username = f'teacher{i+1}'
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username,
                    email=f'teacher{i+1}@example.com',
                    password='teacher123',
                    first_name=f'Teacher{i+1}',
                    last_name='Demo',
                    role='teacher'
                )
                Teacher.objects.create(
                    user=user,
                    employee_id=f'TEA{1000+i}',
                    qualification='Bachelor of Science',
                    experience_years=5
                )
                self.stdout.write(f'Created teacher: {username}')
        
        # Assign teachers to classes
        teachers = User.objects.filter(role='teacher')
        for cls in classes.values():
            if not cls.class_teacher:
                cls.class_teacher = teachers.first()
                cls.save()
        
        # Create teacher-subject assignments
        for i, (cls_name, cls) in enumerate(classes.items()):
            for j, teacher in enumerate(teachers):
                if j < len(subjects):
                    subject_list = list(subjects.values())
                    subject = subject_list[j % len(subject_list)]
                    TeacherSubject.objects.get_or_create(
                        teacher=teacher,
                        subject=subject,
                        class_assigned=cls
                    )
        
        # Create parents
        for i in range(5):
            username = f'parent{i+1}'
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username,
                    email=f'parent{i+1}@example.com',
                    password='parent123',
                    first_name=f'Parent{i+1}',
                    last_name='Demo',
                    role='parent'
                )
                Parent.objects.create(
                    user=user,
                    relationship='father',
                    occupation='Business Owner'
                )
                self.stdout.write(f'Created parent: {username}')
        
        # Create students
        parents_list = list(User.objects.filter(role='parent'))
        for i in range(15):
            username = f'student{i+1}'
            if not User.objects.filter(username=username).exists():
                user = User.objects.create_user(
                    username=username,
                    email=f'student{i+1}@example.com',
                    password='student123',
                    first_name=f'Student{i+1}',
                    last_name='Demo',
                    role='student'
                )
                parent = parents_list[i % len(parents_list)]
                cls = list(classes.values())[i % len(classes)]
                Student.objects.create(
                    user=user,
                    enrollment_number=f'STU{1000+i}',
                    class_assigned=cls,
                    parent=parent,
                    emergency_contact='+1234567890'
                )
                self.stdout.write(f'Created student: {username}')
        
        # Create exam types
        exam_types_data = ['CAT 1', 'CAT 2', 'Midterm', 'Final']
        exam_types = {}
        for exam_name in exam_types_data:
            exam_type, created = ExamType.objects.get_or_create(
                name=exam_name,
                defaults={'weight': Decimal('1.0')}
            )
            exam_types[exam_name] = exam_type
            if created:
                self.stdout.write(f'Created exam type: {exam_name}')
        
        # Create grades
        students = Student.objects.all()
        for student in students[:5]:  # Only for first 5 students
            for subject in list(subjects.values())[:3]:
                for exam_name, exam_type in list(exam_types.items())[:2]:
                    Grade.objects.get_or_create(
                        student=student,
                        subject=subject,
                        exam_type=exam_type,
                        defaults={
                            'marks': Decimal('75.5'),
                            'total_marks': Decimal('100'),
                            'created_by': teachers.first()
                        }
                    )
        
        self.stdout.write(self.style.SUCCESS('Created grades'))
        
        # Create fee structures
        for cls in classes.values():
            FeeStructure.objects.get_or_create(
                class_assigned=cls,
                defaults={
                    'tuition_fee': Decimal('50000'),
                    'activity_fee': Decimal('5000'),
                    'library_fee': Decimal('2000'),
                    'sports_fee': Decimal('3000'),
                }
            )
        
        self.stdout.write(self.style.SUCCESS('Created fee structures'))
        
        # Create student fees
        for student in students:
            StudentFee.objects.get_or_create(
                student=student,
                fee_type='Tuition',
                defaults={
                    'amount': Decimal('50000'),
                    'amount_paid': Decimal('25000'),
                    'status': 'partial',
                    'due_date': date.today() + timedelta(days=30)
                }
            )
        
        self.stdout.write(self.style.SUCCESS('Created student fees'))
        
        # Create attendance records
        for student in students[:5]:
            for i in range(10):
                Attendance.objects.get_or_create(
                    student=student,
                    date=date.today() - timedelta(days=i),
                    defaults={
                        'class_assigned': student.class_assigned,
                        'status': 'present' if i % 2 == 0 else 'absent',
                        'marked_by': teachers.first()
                    }
                )
        
        self.stdout.write(self.style.SUCCESS('Created attendance records'))
        
        # Create timetable
        for cls in classes.values():
            for day in range(5):  # Monday to Friday
                for period_num in range(4):
                    teacher = teachers[period_num % len(teachers)]
                    subject = list(subjects.values())[period_num % len(subjects)]
                    Period.objects.get_or_create(
                        class_assigned=cls,
                        subject=subject,
                        day_of_week=day,
                        start_time=f'{9 + period_num}:00:00',
                        end_time=f'{9 + period_num + 1}:00:00',
                        defaults={
                            'teacher': teacher,
                            'room_number': f'Room {100 + period_num}'
                        }
                    )
        
        self.stdout.write(self.style.SUCCESS('Created timetable'))
        
        # Create announcements
        for i in range(5):
            Announcement.objects.get_or_create(
                title=f'Announcement {i+1}',
                defaults={
                    'content': f'This is sample announcement number {i+1}',
                    'author': User.objects.filter(role='admin').first(),
                    'priority': ['low', 'medium', 'high', 'urgent'][i % 4],
                    'target_audience': 'all'
                }
            )
        
        self.stdout.write(self.style.SUCCESS('Created announcements'))
        self.stdout.write(self.style.SUCCESS('Data seeding completed successfully!'))
