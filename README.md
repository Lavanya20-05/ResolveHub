# ResolveHub — IT Helpdesk & Ticket Management System

A full stack web application designed to streamline IT support requests within organizations. ResolveHub enables employees to raise, manage and track technical issues while allowing IT administrators to monitor and resolve support tickets efficiently.

## Live Demo

[Launch ResolveHub](https://resolvehub.pythonanywhere.com/)

Hosted on PythonAnywhere.

## Problem Statement

Organizations often manage technical complaints through emails, phone calls and informal communication, making it difficult to track issues, prioritize requests and monitor resolution progress.

ResolveHub provides a centralized platform for managing the entire support ticket lifecycle.

## Features

### Employee Portal

- User registration, login and logout
- Create and track support tickets
- Edit and delete eligible open tickets
- Categorize issues and assign priorities
- View ticket status and resolution notes
- Search and filter personal tickets

### Administrator Portal

- Role-based administrator dashboard
- View and manage all employee tickets
- Update ticket status and resolution notes
- Search and filter support requests
- Monitor ticket statistics

### Backend and Security

- RESTful CRUD APIs
- Session-based authentication
- Role-based access control
- Object-level authorization
- CSRF protection
- Password hashing
- API pagination
- Server-side form validation

## Technology Stack

| Layer | Technologies |
|---|---|
| Frontend | HTML5, CSS3, Bootstrap, JavaScript |
| Backend | Python, Django |
| REST API | Django REST Framework |
| Database | SQLite |
| Database Access | Django ORM |
| Authentication | Django Session Authentication |
| Testing | Django TestCase, DRF APIClient |
| Version Control | Git, GitHub |

## System Architecture

The application follows Django's Model-View-Template (MVT) architecture.

- Model: Defines the database structure and relationships.
- View: Handles business logic, authentication and authorization.
- Template: Renders the responsive user interface.
- REST API: Provides JSON-based access to ticket management functionality.

Both the web interface and REST APIs interact with the same database through Django ORM.

## REST API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /api/tickets/ | List accessible tickets |
| POST | /api/tickets/ | Create a ticket |
| GET | /api/tickets/{id}/ | Retrieve a ticket |
| PUT | /api/tickets/{id}/ | Update a ticket |
| PATCH | /api/tickets/{id}/ | Partially update a ticket |
| DELETE | /api/tickets/{id}/ | Delete a ticket |

All endpoints enforce authentication and applicable access permissions.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Lavanya20-05/ResolveHub.git
cd ResolveHub
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Apply database migrations:

```bash
python manage.py migrate
```

Create an administrator account:

```bash
python manage.py createsuperuser
```

Run the development server:

```bash
python manage.py runserver
```

Access the application:

- Website: http://127.0.0.1:8000/
- Admin panel: http://127.0.0.1:8000/admin/
- REST API: http://127.0.0.1:8000/api/tickets/

## Automated Testing

The application includes 13 automated test cases covering authentication, ticket creation, access restrictions, status management and deletion.

Run the tests:

```bash
python manage.py test tickets -v 2
```

Initial test results:

- Total tests: 13
- Passed: 13
- Failed: 0

## Future Enhancements

- Email notifications
- Ticket assignment to IT support staff
- Service Level Agreement tracking
- File attachments
- PostgreSQL integration
- Advanced analytics and reporting

## Developer

**Lavanya G**

Developed as a Python full stack portfolio project demonstrating web development, database management, REST API integration, authentication, authorization and automated testing.