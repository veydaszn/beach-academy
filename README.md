📚 Beach Academy School Management System (SMS)

A modern School Management System built with Django REST Framework (Backend) and React (Frontend), using PostgreSQL as the database.
Designed for Admins, Teachers, Students, and Parents with secure JWT authentication and full RBAC.

🚀 Features
🔐 Authentication & Roles

JWT login

Admin, Teacher, Student, Parent roles

Role-based access

Password reset & profile updates

👨‍🎓 Students

Create / update / delete students

Student profiles with photo upload

Assign classes & subjects

Link to parent accounts

👪 Parents

Parent accounts

View child's performance, fees, attendance

👩‍🏫 Teachers

Teacher profiles

Assigned classes & subjects

🏫 Classes & Subjects

Create classes

Set class teacher

Manage subjects

Student + teacher subject mapping

📅 Attendance

Daily class attendance

Attendance history

Teachers mark attendance

Parents view attendance

📝 Exams & Grades

Exam types (Midterm, Final, CAT…)

Enter marks

Generate report cards

Class ranking & analytics

💵 Fees & Payments

Fee structure setup

Record student payments

Outstanding balance tracking

Parent portal for statements

📆 Timetable

Weekly class & teacher timetables

Conflict detection

📢 Messaging

School announcements

Teacher ↔ Parent messaging

📊 Dashboard

Student counts

Fee summaries

Attendance overview

Performance charts

🛠️ Tech Stack
Backend

Django

Django REST Framework

PostgreSQL

SimpleJWT

Frontend

React

Axios

Tailwind / MUI (your choice)

▶️ Running the Project
Backend
cd backend
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

Frontend
cd frontend
npm install
npm start
