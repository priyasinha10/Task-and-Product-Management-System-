# Task-and-Product-Management-System-

**Task Management API**
A Django REST Framework-based project implementing a Task Management System with JWT Authentication, Celery + RabbitMQ, Soft/Hard Deletes, Rate Limiting, and Postman API Collections.

**Features**:
1) JWT Authentication (djangorestframework-simplejwt)
2) Task Management with CRUD + soft/hard delete + recovery
3) Users, Products, Tasks, Notifications apps
4) Celery + RabbitMQ for async jobs (e.g., send reminders)
5) PostgreSQL as DB
6) Unit Tests for each Apps with coverage
7) Postman Collection for API testing

**Virtual Environment Setup:**
python -m venv task_venv
source task_venv/bin/activate
pip install -r requirements.txt

**Project contains 4 apps:**
users → authentication, JWT login/signup
tasks → task CRUD, soft/hard delete, reminder
products → product catalog
notifications → celery tasks for reminders

python manage.py startapp users
python manage.py startapp tasks
python manage.py startapp products
python manage.py startapp notifications

python manage.py makemigrations
python manage.py migrate


**Accounts App (Authentication & User Management)**

Handles user registration, authentication, and account management using JWT.

Features:
User Registration (sign up)
Login with JWT tokens (access + refresh)
Logout (blacklist refresh token)
Password Reset (via email)


**Categories App****
Handles categories and subcategories with a hierarchical structure.

Features:
Create categories and subcategories
Nested hierarchy (parent/child relationship)
Active/Inactive toggle
Soft delete & recovery
Audit trail (created_by, updated_by)

**Products App**
Handles product catalog linked with categories.

Features:
CRUD operations for products
Each product linked to a category (FK)
Stock management & pricing
Active/Inactive toggle
Soft delete & recovery
Audit trail (created_by, updated_by)

**Task App****
Handles task management for authenticated users.

Features:
CRUD operations for tasks
Assign tasks to authenticated users
Task status → pending, inprogress, completed
Filtering by status & product
Sorting by due date
Soft delete & recovery
Celery reminders for due dates


**Celery for Asynchronous Reminder Emails****

The project uses Celery + RabbitMQ to send task reminder emails asynchronously.
This ensures that API requests remain fast and responsive, while background workers handle time-consuming operations like sending emails.

**Workflow of Reminder Emails****
1)User creates a task with a due date.
2)A reminder job is scheduled (e.g., 24 hours before the due date).
3)Celery worker picks up the job and sends the email.
4)User receives the reminder without blocking the API.


