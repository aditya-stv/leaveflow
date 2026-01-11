# Overview

This is a Leave Application Management System built with Python Flask that handles the complete lifecycle of student leave requests through a multi-level approval workflow. The system supports four distinct user roles (Students, Parents, HoDs, and Admins) with role-based access controls and automated email notifications for approvals.

The application manages leave requests from submission through a three-tier approval process: Parent → Head of Department → Admin. It includes file upload capabilities for supporting documents, one-click email approval/rejection links, and comprehensive dashboards for each user role.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Web Framework & Backend
- **Flask Application**: Core web framework with session-based authentication
- **SQLAlchemy ORM**: Database abstraction layer using DeclarativeBase
- **Role-Based Access Control**: Decorator-based authentication system with role verification
- **File Upload Management**: Secure file handling with type validation and size limits (16MB max)

## Database Design
- **SQLite Database**: Single-file database for development and deployment simplicity
- **Three Main Models**:
  - **User Model**: Handles all user types (student, parent, hod, admin) with department linking
  - **Leave Model**: Manages leave requests with multi-stage approval tracking
  - **Token Model**: Enables one-click email approval/rejection with expiry timestamps
- **Approval Workflow Tracking**: Separate status fields for parent, HoD, and admin approvals

## Email Integration
- **Gmail SMTP**: Automated email notifications using app-specific passwords
- **One-Click Approval**: Secure token-based approval/rejection links in emails
- **HTML Email Templates**: Responsive email design with action buttons
- **Role-Specific Content**: Customized email content based on recipient role

## Frontend Architecture
- **Server-Side Rendering**: Jinja2 templating with Flask
- **Bootstrap 5**: Dark theme UI framework via CDN
- **Font Awesome**: Icon library for enhanced visual elements
- **Responsive Design**: Mobile-first approach with responsive grid layouts
- **Role-Based Dashboards**: Customized interfaces for each user role with relevant statistics

## Security & Authentication
- **Plain Text Passwords**: As specified in requirements (note: not recommended for production)
- **Session Management**: Flask session-based user state management
- **CSRF Protection**: Form-based security measures
- **File Upload Security**: Extension validation and secure filename handling
- **Token Expiry**: Time-limited approval tokens to prevent abuse

## Application Workflow
1. **Student Submission**: Leave request with optional file attachments
2. **Parent Approval**: Email notification with one-click approval/rejection
3. **HoD Approval**: Department-specific approval after parent consent
4. **Admin Final Approval**: System-wide final authorization
5. **Status Tracking**: Real-time status updates visible to all stakeholders

# External Dependencies

## Email Service
- **Gmail SMTP**: smtp.gmail.com:587 for automated email delivery
- **App Password Authentication**: Hardcoded credentials for hostel account
- **HTML Email Support**: Rich email formatting with embedded action links

## Frontend Libraries
- **Bootstrap 5 CDN**: CSS framework for responsive design and dark theme
- **Font Awesome CDN**: Icon library for enhanced user interface elements

## File Storage
- **Local File System**: Static uploads directory for document attachments
- **Allowed File Types**: PDF, DOC, DOCX, TXT, PNG, JPG, JPEG, GIF formats
- **File Size Limits**: 16MB maximum upload size restriction

## Database
- **SQLite**: Embedded database requiring no additional server setup
- **SQLAlchemy**: Python ORM for database operations and model management

## Deployment Infrastructure
- **Render Platform**: Cloud hosting platform for application deployment
- **Gunicorn WSGI**: Production web server for Flask application serving
- **ProxyFix Middleware**: Request header handling for reverse proxy environments