# CCSA Case Submission System - Setup Guide

## Quick Start

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local frontend development)
- Python 3.9+ (for local backend development)

### Using Docker (Recommended)

1. Clone the repository and navigate to the project:
```bash
cd windsurf-project-3/docker
```

2. Start all services:
```bash
docker-compose up -d
```

3. Access the application:
- Frontend: http://localhost:3000
- Backend API: http://localhost:8000/api/v1/
- API Documentation: http://localhost:8000/api/docs/
- Django Admin: http://localhost:8000/admin/

4. Create a superuser:
```bash
docker-compose exec backend python manage.py createsuperuser
```

### Manual Setup

#### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Create a `.env` file based on `.env.example`:
```bash
cp .env.example .env
# Edit .env with your configuration
```

5. Run migrations:
```bash
python manage.py migrate
```

6. Create a superuser:
```bash
python manage.py createsuperuser
```

7. Start the development server:
```bash
python manage.py runserver
```

#### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

## Environment Variables

### Backend (.env)
```
DEBUG=True
SECRET_KEY=your-secret-key-here
DB_NAME=ccsa_db
DB_USER=postgres
DB_PASSWORD=password
DB_HOST=localhost
DB_PORT=5432
REDIS_URL=redis://localhost:6379/0
ALLOWED_HOSTS=localhost,127.0.0.1
```

### Frontend (.env)
```
REACT_APP_API_URL=http://localhost:8000/api/v1
```

## Default Ports

| Service | Port |
|---------|------|
| Frontend | 3000 |
| Backend API | 8000 |
| PostgreSQL | 5432 |
| Redis | 6379 |

## API Endpoints

### Authentication
- `POST /api/v1/auth/login/` - Login
- `POST /api/v1/auth/register/` - Register
- `POST /api/v1/auth/logout/` - Logout
- `POST /api/v1/auth/refresh/` - Refresh token
- `GET /api/v1/auth/me/` - Get current user

### Cases
- `GET /api/v1/cases/` - List cases
- `POST /api/v1/cases/` - Create case
- `GET /api/v1/cases/{id}/` - Get case details
- `PATCH /api/v1/cases/{id}/` - Update case
- `POST /api/v1/cases/{id}/update_status/` - Update case status
- `GET /api/v1/cases/{id}/notes/` - Get case notes
- `POST /api/v1/cases/{id}/notes/` - Add case note
- `GET /api/v1/cases/my_cases/` - Get my cases

### Documents
- `GET /api/v1/documents/` - List documents
- `POST /api/v1/documents/` - Upload document
- `GET /api/v1/documents/{id}/download/` - Download document

### Users
- `GET /api/v1/users/` - List users (admin only)
- `GET /api/v1/users/me/` - Get current user profile

### Workflows
- `GET /api/v1/workflows/triage_queue/` - Get triage queue
- `GET /api/v1/workflows/my_assignments/` - Get my assignments
- `POST /api/v1/workflows/assign_case/` - Assign case

### Reports
- `GET /api/v1/reports/cases_summary/` - Cases summary
- `GET /api/v1/reports/processing_times/` - Processing times
- `GET /api/v1/reports/submission_volume/` - Submission volume

## User Roles

- **Public**: Can submit and track their own cases
- **Staff**: Can view, assign, and manage cases
- **Admin**: Full system access including user management and reports

## Security Features

- JWT-based authentication
- Role-based access control (RBAC)
- Audit logging for all actions
- File upload validation and scanning
- Rate limiting on API endpoints
- CORS protection
- SQL injection prevention via ORM
- XSS protection

## Support

For issues or questions, please contact the CCSA IT support team.
