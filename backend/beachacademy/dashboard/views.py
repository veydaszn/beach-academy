from rest_framework import viewsets, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def admin_dashboard(request):
    """Admin dashboard with key metrics"""
    from students.models import Student
    from teachers.models import Teacher
    from attendance.models import Attendance
    from grades.models import Grade
    from fees.models import StudentFee
    from announcements.models import Announcement
    from datetime import datetime, timedelta
    
    today = datetime.now().date()
    last_7_days = today - timedelta(days=7)
    
    total_students = Student.objects.filter(is_active=True).count()
    total_teachers = Teacher.objects.filter(is_active=True).count()
    total_parents = User.objects.filter(role='parent', is_active=True).count()
    
    total_fees = StudentFee.objects.aggregate(total=models.Sum('amount'))['total'] or 0
    fees_collected = StudentFee.objects.aggregate(total=models.Sum('amount_paid'))['total'] or 0
    outstanding_fees = total_fees - fees_collected
    
    attendance_today = Attendance.objects.filter(date=today).count()
    attendance_present = Attendance.objects.filter(date=today, status='present').count()
    
    total_grades = Grade.objects.count()
    average_score = Grade.objects.aggregate(avg=models.Avg('marks'))['avg'] or 0
    
    recent_announcements = Announcement.objects.filter(is_active=True)[:5]
    
    return Response({
        'summary': {
            'total_students': total_students,
            'total_teachers': total_teachers,
            'total_parents': total_parents,
            'active_users': User.objects.filter(is_active=True).count(),
        },
        'finances': {
            'total_fees': float(total_fees),
            'fees_collected': float(fees_collected),
            'outstanding_fees': float(outstanding_fees),
            'collection_percentage': round((fees_collected / total_fees * 100) if total_fees > 0 else 0, 2)
        },
        'attendance': {
            'students_present_today': attendance_present,
            'total_attendance_records_today': attendance_today,
            'attendance_percentage': round((attendance_present / attendance_today * 100) if attendance_today > 0 else 0, 2)
        },
        'academics': {
            'total_grades_recorded': total_grades,
            'average_score': float(average_score),
        },
        'recent_announcements': [{
            'title': a.title,
            'priority': a.priority,
            'published_at': a.published_at
        } for a in recent_announcements]
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def student_dashboard(request):
    """Student dashboard"""
    from students.models import Student
    from grades.models import Grade, ResultSlip
    from attendance.models import Attendance
    from fees.models import StudentFee
    from announcements.models import Announcement
    from datetime import datetime, timedelta
    
    try:
        student = Student.objects.get(user=request.user)
    except Student.DoesNotExist:
        return Response({'error': 'Student profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    today = datetime.now().date()
    last_30_days = today - timedelta(days=30)
    
    # Grades
    recent_grades = Grade.objects.filter(student=student).order_by('-created_at')[:10]
    average_score = sum([g.marks for g in recent_grades]) / max(1, recent_grades.count())
    
    # Attendance
    attendance_records = Attendance.objects.filter(student=student, date__gte=last_30_days)
    attendance_percentage = round((attendance_records.filter(status='present').count() / max(1, attendance_records.count())) * 100, 2)
    
    # Fees
    student_fees = StudentFee.objects.filter(student=student)
    total_fees = sum([f.amount for f in student_fees])
    fees_paid = sum([f.amount_paid for f in student_fees])
    outstanding = total_fees - fees_paid
    
    # Result slips
    result_slips = ResultSlip.objects.filter(student=student).order_by('-generated_at')[:3]
    
    # Announcements
    announcements = Announcement.objects.filter(
        is_active=True,
        target_audience__in=['students', 'all']
    ).order_by('-published_at')[:5]
    
    return Response({
        'student_info': {
            'name': student.user.get_full_name(),
            'enrollment_number': student.enrollment_number,
            'class': student.class_assigned.name if student.class_assigned else None,
        },
        'academics': {
            'average_score': float(average_score),
            'recent_grades_count': recent_grades.count(),
            'latest_subjects': list(set([g.subject.name for g in recent_grades]))
        },
        'attendance': {
            'attendance_percentage': attendance_percentage,
            'present_count': attendance_records.filter(status='present').count(),
            'absent_count': attendance_records.filter(status='absent').count(),
            'total_records': attendance_records.count()
        },
        'fees': {
            'total_fees': float(total_fees),
            'amount_paid': float(fees_paid),
            'outstanding': float(outstanding),
            'payment_status': 'Paid' if outstanding == 0 else f"{outstanding} outstanding"
        },
        'class_position': result_slips[0].class_position if result_slips else 'N/A',
        'announcements': [{
            'title': a.title,
            'priority': a.priority,
            'published_at': a.published_at
        } for a in announcements]
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def teacher_dashboard(request):
    """Teacher dashboard"""
    from teachers.models import Teacher
    from classes.models import TeacherSubject
    from attendance.models import Attendance
    from grades.models import Grade
    from datetime import datetime, timedelta
    
    try:
        teacher = Teacher.objects.get(user=request.user)
    except Teacher.DoesNotExist:
        return Response({'error': 'Teacher profile not found'}, status=status.HTTP_404_NOT_FOUND)
    
    # Classes and subjects
    teacher_subjects = TeacherSubject.objects.filter(teacher=request.user)
    classes = set([ts.class_assigned for ts in teacher_subjects])
    total_students = 0
    for cls in classes:
        total_students += cls.students.count()
    
    # Recent grades entered
    recent_grades = Grade.objects.filter(created_by=request.user).order_by('-created_at')[:10]
    
    # Attendance marked
    today = datetime.now().date()
    attendance_today = Attendance.objects.filter(marked_by=request.user, date=today).count()
    
    return Response({
        'teacher_info': {
            'name': request.user.get_full_name(),
            'employee_id': teacher.employee_id,
            'qualification': teacher.qualification,
            'experience_years': teacher.experience_years,
        },
        'classes': {
            'total_classes': len(classes),
            'class_list': [{'id': c.id, 'name': c.name, 'level': c.level} for c in classes],
            'total_students': total_students
        },
        'subjects': {
            'total_subjects': teacher_subjects.values('subject').distinct().count(),
            'subject_list': list(set([ts.subject.name for ts in teacher_subjects]))
        },
        'recent_activity': {
            'grades_entered_today': recent_grades.filter(created_at__date=today).count(),
            'attendance_marked_today': attendance_today,
            'total_grades_recorded': recent_grades.count()
        }
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def parent_dashboard(request):
    """Parent dashboard"""
    from students.models import Student
    from grades.models import Grade
    from attendance.models import Attendance
    from fees.models import StudentFee
    from announcements.models import Announcement
    from datetime import datetime, timedelta
    
    children = Student.objects.filter(parent=request.user)
    
    children_data = []
    for child in children:
        # Grades
        recent_grades = Grade.objects.filter(student=child).order_by('-created_at')[:5]
        avg_score = sum([g.marks for g in recent_grades]) / max(1, recent_grades.count())
        
        # Attendance
        last_30_days = datetime.now().date() - timedelta(days=30)
        attendance = Attendance.objects.filter(student=child, date__gte=last_30_days)
        att_percentage = round((attendance.filter(status='present').count() / max(1, attendance.count())) * 100, 2)
        
        # Fees
        student_fees = StudentFee.objects.filter(student=child)
        total_fees = sum([f.amount for f in student_fees])
        paid = sum([f.amount_paid for f in student_fees])
        outstanding = total_fees - paid
        
        children_data.append({
            'name': child.user.get_full_name(),
            'enrollment': child.enrollment_number,
            'class': child.class_assigned.name if child.class_assigned else None,
            'academic_performance': {
                'average_score': float(avg_score),
                'grades_count': recent_grades.count()
            },
            'attendance': {
                'percentage': att_percentage,
                'present': attendance.filter(status='present').count(),
                'absent': attendance.filter(status='absent').count()
            },
            'fees': {
                'total': float(total_fees),
                'paid': float(paid),
                'outstanding': float(outstanding)
            }
        })
    
    announcements = Announcement.objects.filter(
        is_active=True,
        target_audience__in=['parents', 'all']
    ).order_by('-published_at')[:5]
    
    return Response({
        'children': children_data,
        'announcements': [{
            'title': a.title,
            'priority': a.priority,
            'published_at': a.published_at
        } for a in announcements]
    })
