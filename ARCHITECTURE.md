# Beach Academy Management System - Architecture & Design

## System Overview

The Beach Academy Management System is a comprehensive school/academy management platform built with Django REST Framework. It provides role-based access control and manages all aspects of school operations.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     FRONTEND (React/Vue/Angular)                 │
│                     (To be implemented)                          │
└────────────────────────┬────────────────────────────────────────┘
                         │ HTTP/REST API
┌────────────────────────▼────────────────────────────────────────┐
│                    API Gateway & Middleware                      │
│   ┌──────────────────────────────────────────────────────────┐  │
│   │  CORS  │  JWT Auth  │  Rate Limiting  │  Logging  │     │  │
│   └──────────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│          Django REST Framework (DRF) Application                 │
├─────────────────────────────────────────────────────────────────┤
│ ┌────────────────────────────────────────────────────────────┐ │
│ │  URL Routing & View Controllers                           │ │
│ ├────────┬────────┬────────┬────────┬────────┬────────────┤ │
│ │Accounts│Students│Teachers│Parents│Classes│Others      │ │
│ └────────┴────────┴────────┴────────┴────────┴────────────┘ │
│                                                               │
│ ┌────────────────────────────────────────────────────────────┐ │
│ │  Business Logic & Serializers                             │ │
│ └────────────────────────────────────────────────────────────┘ │
│                                                               │
│ ┌────────────────────────────────────────────────────────────┐ │
│ │  Authentication & Permissions                             │ │
│ ├────────────────────────────────────────────────────────────┤ │
│ │ JWT Tokens │ Role-Based Access │ Object Permissions      │ │
│ └────────────────────────────────────────────────────────────┘ │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                   ORM & Data Models                              │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Users │ Students │ Teachers │ Parents │ Classes │ etc  │   │
│  └─────────────────────────────────────────────────────────┘   │
└────────────────────────┬────────────────────────────────────────┘
                         │
┌────────────────────────▼────────────────────────────────────────┐
│                  Database Layer                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  PostgreSQL / SQLite                                  │   │
│  │  - User Management                                    │   │
│  │  - Academic Records                                  │   │
│  │  - Financial Data                                    │   │
│  │  - Communication                                     │   │
│  │  - Scheduling                                        │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## Module Structure

### 1. Core Authentication (`accounts`)
- **Purpose**: User management and authentication
- **Models**: User (custom AbstractUser)
- **Features**:
  - JWT token generation and validation
  - Password reset and change
  - Profile management
  - Role-based user creation
- **Endpoints**: `/api/v1/accounts/`

### 2. Student Management (`students`)
- **Purpose**: Manage student information and profiles
- **Models**: Student
- **Features**:
  - Student enrollment
  - Parent linking
  - Academic history tracking
  - Photo upload
- **Endpoints**: `/api/v1/students/`
- **Dependencies**: User, Class, Parent

### 3. Teacher Management (`teachers`)
- **Purpose**: Manage teacher information
- **Models**: Teacher
- **Features**:
  - Teacher profiles
  - Qualification tracking
  - Experience management
  - Subject assignment viewing
- **Endpoints**: `/api/v1/teachers/`
- **Dependencies**: User, Subject, Class

### 4. Parent Management (`parents`)
- **Purpose**: Parent accounts and portal access
- **Models**: Parent
- **Features**:
  - Parent profiles
  - Children linking
  - Portal access for children's data
  - Fee and attendance viewing
- **Endpoints**: `/api/v1/parents/`
- **Dependencies**: User, Student

### 5. Classes & Subjects (`classes`)
- **Purpose**: Class and subject management
- **Models**: Class, Subject, TeacherSubject
- **Features**:
  - Class creation and management
  - Subject management
  - Teacher-subject-class mapping
  - Class capacity tracking
- **Endpoints**: `/api/v1/classes/`
- **Dependencies**: User, Teacher

### 6. Attendance System (`attendance`)
- **Purpose**: Daily attendance tracking
- **Models**: Attendance
- **Features**:
  - Bulk attendance marking
  - Attendance history
  - Attendance statistics
  - Status tracking (Present, Absent, Late, Excused)
- **Endpoints**: `/api/v1/attendance/`
- **Dependencies**: Student, Class, User (teacher)

### 7. Grades & Exams (`grades`)
- **Purpose**: Academic performance tracking
- **Models**: Grade, ExamType, ResultSlip
- **Features**:
  - Grade recording
  - Automatic grading (A-F)
  - Result slip generation
  - Class ranking
  - Performance analytics
- **Endpoints**: `/api/v1/grades/`
- **Dependencies**: Student, Subject, ExamType

### 8. Fees & Payments (`fees`)
- **Purpose**: Financial management
- **Models**: FeeStructure, StudentFee, Payment
- **Features**:
  - Fee structure definition
  - Student fee statements
  - Payment recording
  - Outstanding balance tracking
  - Payment reports
- **Endpoints**: `/api/v1/fees/`
- **Dependencies**: Student, Class

### 9. Timetable Management (`timetable`)
- **Purpose**: Class and teacher scheduling
- **Models**: Period, TeacherTimetable
- **Features**:
  - Weekly timetable creation
  - Teacher schedule management
  - Conflict detection
  - Room assignment
- **Endpoints**: `/api/v1/timetable/`
- **Dependencies**: Class, Subject, User (teacher)

### 10. Messaging (`messaging`)
- **Purpose**: Internal communication
- **Models**: Conversation, Message, MessageRead
- **Features**:
  - Private conversations
  - Message history
  - Read/unread tracking
  - Multi-participant support
- **Endpoints**: `/api/v1/messaging/`
- **Dependencies**: User

### 11. Announcements (`announcements`)
- **Purpose**: School-wide announcements
- **Models**: Announcement, AnnouncementRead
- **Features**:
  - Priority-based announcements
  - Audience targeting
  - Read tracking
  - Expiration management
- **Endpoints**: `/api/v1/announcements/`
- **Dependencies**: User

### 12. Dashboard & Analytics (`dashboard`)
- **Purpose**: Role-specific insights and metrics
- **Features**:
  - Admin dashboard (overview metrics)
  - Student dashboard (academic info)
  - Teacher dashboard (class info)
  - Parent dashboard (children info)
- **Endpoints**: `/api/v1/dashboard/`
- **Dependencies**: All modules

## Data Flow Diagrams

### User Registration & Login Flow

```
┌─────────────┐
│ User        │
└──────┬──────┘
       │ POST /register
       ▼
┌─────────────────────┐
│ RegisterSerializer  │
└──────┬──────────────┘
       │ validate & create
       ▼
┌─────────────────────┐
│ User Model          │
└──────┬──────────────┘
       │ user created
       ▼
┌─────────────────────┐
│ Return User Data    │
└─────────────────────┘

       │ POST /login
       ▼
┌─────────────────────┐
│ TokenObtainPair     │
└──────┬──────────────┘
       │ validate credentials
       ▼
┌─────────────────────┐
│ JWT Token Generated │
└──────┬──────────────┘
       │ access + refresh tokens
       ▼
┌─────────────────────┐
│ Return Tokens       │
└─────────────────────┘
```

### Attendance Marking Flow

```
┌──────────────────────┐
│ Teacher              │
└──────┬───────────────┘
       │ POST /bulk_mark
       ▼
┌──────────────────────┐
│ Validate Permission  │
│ (teacher role check) │
└──────┬───────────────┘
       │ OK
       ▼
┌──────────────────────┐
│ BulkAttendance       │
│ Serializer Validate  │
└──────┬───────────────┘
       │ valid data
       ▼
┌──────────────────────────┐
│ For each student:        │
│ - Create/Update          │
│   Attendance record      │
│ - Set status & remarks   │
└──────┬───────────────────┘
       │ saved
       ▼
┌──────────────────────┐
│ Return Success       │
│ + Count Created      │
└──────────────────────┘
```

### Grade Recording & Result Generation

```
┌──────────────────┐
│ Teacher          │
└────┬─────────────┘
     │ POST /grades/grades
     ▼
┌──────────────────┐
│ Validate         │
│ Permission       │
└────┬─────────────┘
     │ OK
     ▼
┌──────────────────────┐
│ Grade Model          │
│ - Save marks         │
│ - Auto-calc grade    │
└────┬─────────────────┘
     │ saved
     ▼
┌──────────────────────┐
│ Admin requests       │
│ result slip gen      │
└────┬─────────────────┘
     │ POST /generate
     ▼
┌──────────────────────────┐
│ For each student:        │
│ - Calculate avg score    │
│ - Calculate position     │
│ - Create ResultSlip      │
└────┬─────────────────────┘
     │ completed
     ▼
┌──────────────────────┐
│ Return slips         │
│ + Statistics         │
└──────────────────────┘
```

## Database Schema Relationships

### Core Relationships

```
User (1) -------- (1) Student
         └─ (1) Teacher
         └─ (1) Parent

Student (M) -------- (1) Class
         └─ (1) Parent (student's parent)

Class (1) -------- (1) Teacher (class teacher)
     └─ (M) Subject
     └─ (M) Period

Subject (M) -------- (M) Class
        └─ (M) Teacher (via TeacherSubject)

Teacher (M) -------- (M) Class (via TeacherSubject)
       └─ (M) Subject (via TeacherSubject)

Student (1) -------- (M) Attendance
        └─ (M) Grade
        └─ (M) StudentFee
        └─ (1) ResultSlip

Announcement (M) -------- (M) User (read_by)
Message (M) -------- (M) User (participants via Conversation)
```

## Security Architecture

### Authentication Layer
```
┌─────────────────┐
│ Username/Pass   │
└────────┬────────┘
         │
         ▼
┌──────────────────────┐
│ Verify Credentials   │
└────────┬─────────────┘
         │ Valid
         ▼
┌──────────────────────┐
│ Generate JWT Token   │
│ - Access (5 min)     │
│ - Refresh (1 day)    │
└────────┬─────────────┘
         │
         ▼
┌──────────────────────┐
│ Return to Client     │
└──────────────────────┘

┌──────────────────────┐
│ Subsequent Requests  │
│ Authorization header │
└────────┬─────────────┘
         │
         ▼
┌──────────────────────┐
│ Validate JWT Token   │
└────────┬─────────────┘
         │ Valid
         ▼
┌──────────────────────┐
│ Check User Roles     │
└────────┬─────────────┘
         │ Authorized
         ▼
┌──────────────────────┐
│ Process Request      │
└──────────────────────┘
```

### Authorization Layer
```
Request → Permission Classes → Check Role → Check Object Permissions → Granted/Denied
```

## Performance Considerations

### Caching Strategy
- Cache frequently accessed data (classes, subjects)
- Use Redis for session storage
- Cache computed values (class rankings, grade averages)

### Query Optimization
- Use `select_related()` for ForeignKey fields
- Use `prefetch_related()` for ManyToMany fields
- Index frequently filtered fields
- Pagination for large datasets

### Scalability
- Horizontal scaling with load balancer
- Database read replicas for heavy queries
- CDN for media files
- Task queue for heavy operations (Celery)

## Deployment Architecture

### Development
```
Local Machine
├── Django Development Server
├── SQLite Database
└── Static Files (DEBUG=True)
```

### Production
```
┌────────────────┐
│ Load Balancer  │
│ (Nginx)        │
└────────┬───────┘
         │
    ┌────┴────────┐
    ▼             ▼
┌─────────┐  ┌─────────┐
│Django 1 │  │Django 2 │  (Multiple instances)
│WSGI App │  │WSGI App │  (Gunicorn/uWSGI)
└────┬────┘  └────┬────┘
     │            │
     └───┬────────┘
         ▼
    ┌─────────────────┐
    │ PostgreSQL DB   │
    │ (Primary +      │
    │  Replicas)      │
    └─────────────────┘
    
    ┌─────────────────┐
    │ Redis Cache     │
    │ (Session/Cache) │
    └─────────────────┘
    
    ┌─────────────────┐
    │ S3/CDN          │
    │ (Media Files)   │
    └─────────────────┘
```

## API Design Patterns

### RESTful Endpoints
```
Resources:
/api/v1/{resource}/                 # List & Create
/api/v1/{resource}/{id}/            # Retrieve, Update, Delete
/api/v1/{resource}/{id}/{action}/   # Custom actions

Example:
GET    /api/v1/students/                          # List all
POST   /api/v1/students/                          # Create
GET    /api/v1/students/1/                        # Retrieve
PUT    /api/v1/students/1/                        # Update
DELETE /api/v1/students/1/                        # Delete
POST   /api/v1/students/by_class/?class_id=1     # Custom filter
GET    /api/v1/students/1/grades/                 # Related resource
```

### Versioning Strategy
- API version in URL path: `/api/v1/`
- Allow multiple versions during transition
- Deprecation notices in headers

## Error Handling

### HTTP Status Codes
- 200: Success
- 201: Created
- 204: No Content
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 409: Conflict
- 500: Server Error

### Error Response Format
```json
{
  "detail": "Error message",
  "code": "error_code",
  "field_errors": {
    "field_name": ["error message"]
  }
}
```

## Testing Strategy

### Unit Tests
- Model tests
- Serializer tests
- Permission tests

### Integration Tests
- API endpoint tests
- Database transaction tests
- Authentication flow tests

### E2E Tests
- Complete user workflows
- Cross-module interactions

## Future Enhancements

1. **Real-time Features**
   - WebSocket for live messaging
   - Real-time notifications
   - Live class sessions

2. **Advanced Analytics**
   - Student performance predictions
   - Attendance pattern analysis
   - Financial forecasting

3. **Mobile App**
   - Native iOS/Android apps
   - Offline sync capabilities

4. **Integration**
   - Payment gateway integration
   - Email/SMS notifications
   - Third-party API integrations

5. **Advanced Features**
   - Document management
   - Leave management
   - Transport management
   - Library management

## Conclusion

The Beach Academy Management System is designed with scalability, security, and maintainability in mind. The modular architecture allows for easy extensions and modifications without affecting other components.
