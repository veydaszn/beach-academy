# Beach Academy Management System

A comprehensive Django REST API for managing a complete school/academy system with all essential features for students, teachers, parents, and administrators.

## Features

### 🔐 Authentication & RBAC
- JWT-based authentication (access + refresh tokens)
- User roles: Admin, Teacher, Student, Parent, Staff
- Profile management with profile pictures
- Password reset functionality
- Role-based access control on all endpoints

### 🧑‍🎓 Students Management
- Add, edit, delete students
- Student profiles with personal information
- Class & subject assignment
- Parent linking
- Student photo upload
- Academic history tracking
- Student search and filtering

### 👨‍👩‍👧 Parents Management
- Parent account creation and management
- Linked children viewing
- Access to children's:
  - Grades and academic performance
  - Attendance records
  - Fee statements
  - School announcements

### 👨‍🏫 Teachers Management
- Teacher profiles with qualifications and experience
- Subjects assignment
- Class teaching assignments
- Specialization tracking
- Teacher-subject-class mapping

### 🏫 Classes & Subjects
- Create and manage classes
- Class level management (Primary, Form, etc.)
- Assign class teachers
- Manage subjects per class
- Teacher-subject mapping for classes
- Class capacity management

### 📅 Attendance System
- Daily attendance marking by teachers
- Attendance status: Present, Absent, Late, Excused
- Attendance history viewing
- Parent access to children's attendance
- Class attendance reports
- Attendance statistics and analytics

### 📝 Exams & Grades
- Multiple exam types (CAT, Midterm, Final, etc.)
- Grade entry by subject and exam type
- Automatic grade calculation (A-F)
- Result slip generation
- Student ranking by class and subject
- Class performance analytics
- Grade tracking and history

### 💰 Fees & Payments
- Fee structure per class
- Multiple fee types (tuition, activity, library, sports, other)
- Student fee statements
- Payment recording with receipt tracking
- Payment methods: Cash, Bank Transfer, Card, Cheque
- Outstanding balance tracking
- Payment reports and analytics

### 🕒 Timetable Management
- Weekly class timetables
- Teacher-specific timetables
- Period management with time slots
- Room assignment
- Conflict detection for teacher schedules
- Day-based timetable viewing

### 📢 Notices & Messaging
- School-wide announcements
- Priority-based announcements (Low, Medium, High, Urgent)
- Teacher-parent messaging via conversations
- Read/unread tracking
- Message history
- Audience-specific announcements

### 📊 Dashboard & Analytics
- Role-specific dashboards:
  - **Admin**: Total students, fees, attendance summary, top performers
  - **Student**: Grades, attendance, fees, class position, announcements
  - **Teacher**: Classes, students, grades entered, recent activity
  - **Parent**: Children's performance, attendance, fees, announcements

## API Endpoints

### Authentication
- `POST /api/v1/accounts/auth/register/` - Register new user
- `POST /api/v1/accounts/auth/login/` - Login (JWT token)
- `POST /api/v1/accounts/auth/refresh/` - Refresh token
- `GET /api/v1/accounts/auth/me/` - Get current user profile
- `POST /api/v1/accounts/users/change_password/` - Change password
- `PUT /api/v1/accounts/users/update_profile/` - Update profile

### Students
- `GET/POST /api/v1/students/students/` - List/Create students
- `GET/PUT/DELETE /api/v1/students/students/{id}/` - Retrieve/Update/Delete student
- `GET /api/v1/students/students/by_class/` - Get students by class
- `POST /api/v1/students/students/{id}/link_parent/` - Link parent to student
- `POST /api/v1/students/students/{id}/update_academic_history/` - Update academic history

### Teachers
- `GET/POST /api/v1/teachers/teachers/` - List/Create teachers
- `GET /api/v1/teachers/teachers/{id}/subjects/` - Get teacher's subjects
- `GET /api/v1/teachers/teachers/by_specialization/` - Filter by specialization

### Parents
- `GET/POST /api/v1/parents/parents/` - List/Create parents
- `GET /api/v1/parents/parents/my_children/` - Get my children (parent only)
- `GET /api/v1/parents/parents/my_children_attendance/` - Get children's attendance
- `GET /api/v1/parents/parents/my_children_grades/` - Get children's grades
- `GET /api/v1/parents/parents/my_children_fees/` - Get children's fees

### Classes
- `GET/POST /api/v1/classes/classes/` - List/Create classes
- `GET /api/v1/classes/classes/by_level/` - Get classes by level
- `POST /api/v1/classes/classes/{id}/assign_teacher/` - Assign class teacher
- `GET/POST /api/v1/classes/subjects/` - Subject management
- `GET/POST /api/v1/classes/teacher-subjects/` - Teacher-subject assignment

### Attendance
- `GET/POST /api/v1/attendance/attendance/` - List/Create attendance
- `POST /api/v1/attendance/attendance/bulk_mark/` - Mark attendance for entire class
- `GET /api/v1/attendance/attendance/student_history/` - Get student attendance history
- `GET /api/v1/attendance/attendance/class_report/` - Get class attendance report

### Grades
- `GET/POST /api/v1/grades/grades/` - List/Create grades
- `GET /api/v1/grades/grades/student_grades/` - Get grades for student
- `GET /api/v1/grades/grades/class_ranking/` - Get class ranking
- `GET/POST /api/v1/grades/result-slips/` - Result slip management
- `POST /api/v1/grades/result-slips/generate_result_slips/` - Generate result slips

### Fees
- `GET/POST /api/v1/fees/fee-structures/` - Fee structure management
- `GET/POST /api/v1/fees/student-fees/` - Student fee management
- `GET /api/v1/fees/student-fees/student_statement/` - Get student fee statement
- `GET /api/v1/fees/student-fees/outstanding_balances/` - Get outstanding balances
- `GET/POST /api/v1/fees/payments/` - Payment recording
- `GET /api/v1/fees/payments/payment_report/` - Payment reports

### Timetable
- `GET/POST /api/v1/timetable/periods/` - Period management
- `GET /api/v1/timetable/periods/class_timetable/` - Get class timetable
- `POST /api/v1/timetable/periods/check_conflicts/` - Check schedule conflicts
- `GET /api/v1/timetable/teacher-timetables/my_timetable/` - Get teacher's timetable

### Messaging
- `GET/POST /api/v1/messaging/conversations/` - Manage conversations
- `POST /api/v1/messaging/conversations/start_conversation/` - Start new conversation
- `GET /api/v1/messaging/conversations/{id}/messages/` - Get messages
- `POST /api/v1/messaging/conversations/{id}/send_message/` - Send message
- `POST /api/v1/messaging/conversations/{id}/mark_as_read/` - Mark as read
- `GET /api/v1/messaging/conversations/unread_conversations/` - Get unread

### Announcements
- `GET/POST /api/v1/announcements/announcements/` - List/Create announcements
- `POST /api/v1/announcements/announcements/{id}/mark_as_read/` - Mark as read
- `GET /api/v1/announcements/announcements/unread/` - Get unread announcements
- `GET /api/v1/announcements/announcements/important/` - Get important announcements
- `GET /api/v1/announcements/announcements/for_audience/` - Get for user's role

### Dashboard
- `GET /api/v1/dashboard/admin/` - Admin dashboard
- `GET /api/v1/dashboard/student/` - Student dashboard
- `GET /api/v1/dashboard/teacher/` - Teacher dashboard
- `GET /api/v1/dashboard/parent/` - Parent dashboard

## Installation

### Prerequisites
- Python 3.8+
- Django 4.2+
- PostgreSQL (recommended) or SQLite

### Setup

1. Clone the repository:
```bash
git clone <repo-url>
cd beach-academy/backend
```

2. Create and activate virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create .env file in backend folder:
```
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DATABASE_URL=sqlite:///db.sqlite3
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Create superuser:
```bash
python manage.py createsuperuser
```

7. Load sample data (optional):
```bash
python manage.py seed_data
```

8. Run development server:
```bash
python manage.py runserver
```

Visit `http://localhost:8000/admin/` to access Django admin panel.

## Authentication

All endpoints (except register and login) require JWT authentication.

### Get Token:
```bash
curl -X POST http://localhost:8000/api/v1/accounts/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'
```

Response:
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {...}
}
```

### Use Token:
```bash
curl -H "Authorization: Bearer <access_token>" \
  http://localhost:8000/api/v1/students/students/
```

## Database Models

### Core Models
- User (Custom AbstractUser with roles)
- Student (linked to User)
- Teacher (linked to User)
- Parent (linked to User)
- Class (school class/form)
- Subject

### Academic Models
- Attendance
- Grade
- ExamType
- ResultSlip

### Financial Models
- FeeStructure
- StudentFee
- Payment

### Communication Models
- Announcement
- Message
- Conversation
- MessageRead

### Scheduling Models
- Period (class periods/lessons)
- TeacherTimetable

## Role-Based Access

### Admin
- Full access to all endpoints
- Create/edit/delete users, classes, subjects
- View analytics and reports
- Manage fee structures

### Teacher
- View students in their classes
- Mark attendance
- Enter grades
- View their timetable
- Send messages to parents
- Post announcements

### Student
- View own profile and grades
- View own attendance
- View own fees and payments
- View announcements
- Access parent's messages

### Parent
- View children's profiles
- View children's grades
- View children's attendance
- View children's fees
- Message teachers
- View announcements

### Staff
- Limited administrative access

## Project Structure

```
beach-academy/
├── backend/
│   ├── beachacademy/           # Main project
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── accounts/               # User authentication
│   ├── students/               # Student management
│   ├── teachers/               # Teacher management
│   ├── parents/                # Parent management
│   ├── classes/                # Classes & subjects
│   ├── attendance/             # Attendance system
│   ├── grades/                 # Grades & exams
│   ├── fees/                   # Fees & payments
│   ├── timetable/              # Timetable management
│   ├── messaging/              # Messages & conversations
│   ├── announcements/          # Announcements
│   ├── dashboard/              # Analytics & dashboards
│   ├── manage.py
│   └── db.sqlite3
├── requirements.txt
└── README.md
```

## Testing

Run tests:
```bash
python manage.py test
```

## Deployment

### Docker
```bash
docker-compose up -d
```

### Production Checklist
- [ ] Set DEBUG=False
- [ ] Configure ALLOWED_HOSTS
- [ ] Use PostgreSQL database
- [ ] Set strong SECRET_KEY
- [ ] Configure email settings
- [ ] Set up CORS properly
- [ ] Use HTTPS
- [ ] Set up backups
- [ ] Configure logging

## API Documentation

Full API documentation available at `/api/docs/` when using DRF's browsable API.

### Example Requests

#### Register User
```bash
curl -X POST http://localhost:8000/api/v1/accounts/auth/register/ \
  -H "Content-Type: application/json" \
  -d '{
    "username":"john_doe",
    "email":"john@example.com",
    "password":"SecurePass123",
    "password2":"SecurePass123",
    "first_name":"John",
    "last_name":"Doe",
    "role":"student"
  }'
```

#### Create Student
```bash
curl -X POST http://localhost:8000/api/v1/students/students/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id":1,
    "enrollment_number":"STU001",
    "class_assigned":1,
    "parent":2,
    "emergency_contact":"+1234567890"
  }'
```

#### Mark Attendance
```bash
curl -X POST http://localhost:8000/api/v1/attendance/attendance/bulk_mark/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "class_id":1,
    "date":"2024-01-15",
    "attendance":[
      {"student_id":1,"status":"present"},
      {"student_id":2,"status":"absent","remarks":"Sick"}
    ]
  }'
```

## Contributing

1. Create feature branch: `git checkout -b feature/amazing-feature`
2. Commit changes: `git commit -m 'Add amazing feature'`
3. Push to branch: `git push origin feature/amazing-feature`
4. Open Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Support

For issues and questions, please open an issue on the repository.

## Changelog

### v1.0.0
- Initial release with all core features
- JWT authentication
- Complete student management
- Attendance and grades system
- Fee management
- Messaging and announcements
- Dashboard and analytics
