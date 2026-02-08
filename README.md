# CCSA Case Submission System

A comprehensive web application for digitizing and streamlining the submission of complaints and case-related documents to the Competition Commission South Africa (CCSA).

## Overview

This system provides:
- 24/7 public-facing portal for case submissions
- Secure document management and tracking
- Real-time status updates for applicants
- Admin workflow engine for case handlers
- Integration capabilities with existing CCSA systems
- Compliance with South African data protection standards

## Technology Stack

- **Frontend**: React.js with TailwindCSS and shadcn/ui
- **Backend**: Python Django Framework
- **Database**: PostgreSQL
- **Authentication**: OAuth 2.0/SAML with RBAC
- **Security**: SSL/TLS encryption, audit logging
- **Deployment**: AWS/Azure South African data centres

## Project Structure

```
ccsa-system/
├── backend/          # Django backend application
├── frontend/         # React frontend application
├── docs/            # Documentation
├── docker/          # Docker configuration files
└── scripts/         # Deployment and utility scripts
```

## Getting Started

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL 13+
- Docker (optional)

### Installation

1. Clone the repository
2. Set up the backend:
   ```bash
   cd backend
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver
   ```
3. Set up the frontend:
   ```bash
   cd frontend
   npm install
   npm start
   ```

## Security Features

- Role-based access control (RBAC)
- End-to-end encryption (SSL/TLS)
- Comprehensive audit logging
- Secure document storage
- OAuth 2.0/SAML authentication

## Core Features

### Public Portal
- Guided case submission forms
- Document upload functionality
- Secure payment gateway integration
- Real-time status tracking

### Admin Dashboard
- Case management and triage
- Workflow configuration
- User management
- Reporting and analytics

### API Layer
- RESTful API for integrations
- Secure authentication
- Rate limiting
- Comprehensive documentation

## Compliance

- POPIA (Protection of Personal Information Act) compliant
- South African data sovereignty
- Industry-standard security practices
- Accessibility standards (WCAG 2.1)

## Support

For technical support or questions, please contact the CCSA IT department.
