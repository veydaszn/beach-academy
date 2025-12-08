# Quick Start Guide

## Beach Academy Management System - Getting Started

### 1. Initial Setup

```bash
# Navigate to backend directory
cd beach-academy/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r ../requirements.txt

# Run migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Seed sample data (optional)
python manage.py seed_data

# Run server
python manage.py runserver
```

Visit http://localhost:8000/admin/ with superuser credentials

### 2. Authentication Flow

#### Register a New User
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

#### Login & Get Token
```bash
curl -X POST http://localhost:8000/api/v1/accounts/auth/login/ \
  -H "Content-Type: application/json" \
  -d '{
    "username":"admin",
    "password":"admin123"
  }'
```

Response includes `access` token - use this for all authenticated requests.

#### Refresh Token
```bash
curl -X POST http://localhost:8000/api/v1/accounts/auth/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh":"<refresh_token>"}'
```

### 3. Using Authenticated Endpoints

All endpoints (except register/login) require Bearer token:

```bash
curl -H "Authorization: Bearer <access_token>" \
  http://localhost:8000/api/v1/students/students/
```

### 4. Core Workflows

#### Create a Student
1. First create a User with `role='student'`
2. Create a Student record linked to that User

```bash
# Create student user
POST /api/v1/accounts/auth/register/
{
  "username":"student1",
  "email":"student1@example.com",
  "password":"Pass123",
  "password2":"Pass123",
  "first_name":"John",
  "last_name":"Student",
  "role":"student"
}

# Create student profile (as admin)
POST /api/v1/students/students/
{
  "user_id":5,
  "enrollment_number":"STU001",
  "class_assigned":1,
  "parent":2
}
```

#### Mark Attendance
Only teachers can mark attendance:

```bash
POST /api/v1/attendance/attendance/bulk_mark/
Authorization: Bearer <teacher_token>
{
  "class_id":1,
  "date":"2024-01-15",
  "attendance":[
    {"student_id":1,"status":"present"},
    {"student_id":2,"status":"absent","remarks":"Sick"}
  ]
}
```

#### Record Grades
Only teachers can enter grades:

```bash
POST /api/v1/grades/grades/
Authorization: Bearer <teacher_token>
{
  "student":1,
  "subject":1,
  "exam_type":1,
  "marks":85,
  "total_marks":100
}
```

#### Record Payment
```bash
POST /api/v1/fees/payments/
Authorization: Bearer <admin_token>
{
  "student_fee":1,
  "amount":25000,
  "payment_method":"bank_transfer",
  "payment_date":"2024-01-15",
  "receipt_number":"REC001"
}
```

#### Send Message
```bash
POST /api/v1/messaging/conversations/start_conversation/
Authorization: Bearer <user_token>
{
  "participant_ids":[2, 3]
}

# Then send message
POST /api/v1/messaging/conversations/1/send_message/
Authorization: Bearer <user_token>
{
  "content":"Hello, how are you?"
}
```

#### Post Announcement
```bash
POST /api/v1/announcements/announcements/
Authorization: Bearer <admin_token>
{
  "title":"School is Closed Tomorrow",
  "content":"Due to weather conditions...",
  "priority":"high",
  "target_audience":"all",
  "expires_at":"2024-02-01T00:00:00Z"
}
```

### 5. Dashboard Access

Each role has a specific dashboard:

```bash
# Admin Dashboard
GET /api/v1/dashboard/admin/

# Student Dashboard  
GET /api/v1/dashboard/student/

# Teacher Dashboard
GET /api/v1/dashboard/teacher/

# Parent Dashboard
GET /api/v1/dashboard/parent/
```

### 6. Sample Test Data

After running `seed_data` command, you can test with:

**Admin:**
- Username: `admin`
- Password: `admin123`

**Teachers:**
- Username: `teacher1`, `teacher2`, `teacher3`
- Password: `teacher123`

**Parents:**
- Username: `parent1` - `parent5`
- Password: `parent123`

**Students:**
- Username: `student1` - `student15`
- Password: `student123`

### 7. Common API Patterns

#### List with Filtering
```bash
GET /api/v1/students/students/?is_active=true&class_assigned=1
GET /api/v1/grades/grades/?exam_type=1&student=1
GET /api/v1/announcements/announcements/?priority=high&target_audience=students
```

#### Search
```bash
GET /api/v1/students/students/?search=john
GET /api/v1/teachers/teachers/?search=mathematics
```

#### Pagination
```bash
GET /api/v1/students/students/?page=1&page_size=10
```

#### Ordering
```bash
GET /api/v1/attendance/attendance/?ordering=-date
GET /api/v1/grades/grades/?ordering=marks
```

### 8. Error Handling

Common error responses:

```json
// 400 Bad Request
{"detail": "Invalid request data"}

// 401 Unauthorized
{"detail": "Authentication credentials were not provided"}

// 403 Forbidden
{"detail": "You do not have permission to perform this action"}

// 404 Not Found
{"detail": "Not found"}
```

### 9. File Upload

For profile pictures and student photos:

```bash
POST /api/v1/accounts/users/{id}/update_profile/
Authorization: Bearer <token>
Content-Type: multipart/form-data

profile_picture: <image_file>
```

### 10. Useful Admin URLs

- Django Admin: http://localhost:8000/admin/
- API Root: http://localhost:8000/api/v1/
- API Documentation: http://localhost:8000/api/v1/ (in DRF browsable API)

### 11. Troubleshooting

#### "Token is invalid or expired"
- Refresh token using refresh endpoint
- Re-login if refresh fails

#### "You do not have permission"
- Check user role matches endpoint requirements
- Admin endpoints need `role='admin'`
- Teacher endpoints need `role='teacher'`

#### "Database error"
- Run migrations: `python manage.py migrate`
- Check database connection in settings

#### "Port already in use"
- Run on different port: `python manage.py runserver 8001`

### 12. Next Steps

1. Set up frontend application
2. Configure CORS for your frontend URL
3. Implement proper authentication handling in frontend
4. Create admin dashboards for each role
5. Set up email notifications
6. Configure backups and monitoring
7. Deploy to production server

For detailed API documentation, see `IMPLEMENTATION_GUIDE.md`
