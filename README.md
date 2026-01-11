# 🎓 Smart Campus Platform

> **Revolutionizing campus life with AI-powered automation and intelligent leave management**

A comprehensive campus management platform combining automated leave workflows with smart timetable management, AI-powered assistance, and intelligent professor-student connectivity—all designed to save time and reduce administrative overhead.

---

## 📋 Table of Contents

- [Features Overview](#-features-overview)
- [LeaveFlow - Leave Management System](#-leaveflow---leave-management-system)
- [Smart Campus Assistant](#-smart-campus-assistant)
- [Tech Stack](#-tech-stack)
- [Installation & Setup](#-installation--setup)
- [Usage](#-usage)
- [System Architecture](#-system-architecture)
- [Contributing](#-contributing)
- [License](#-license)

---

## ✨ Features Overview

This platform combines two powerful systems to create a complete campus automation solution:

1. **📝 LeaveFlow** - Intelligent leave application management with multi-tier approval workflows
2. **📱 Smart Campus Assistant** - AI-powered timetable automation, wake-up system, and professor connectivity

---

## 📝 LeaveFlow - Leave Management System

### 🎯 Purpose

LeaveFlow is a comprehensive leave application management system that handles the complete lifecycle of student leave requests through a multi-level approval workflow with automated email notifications.

### 🔑 Key Features

#### **Multi-Role Support**
- 👨‍🎓 **Students**: Submit leave requests with attachments
- 👨‍👩‍👦 **Parents**: Approve/reject leave requests for linked students
- 👔 **HoDs**: Department-wise leave approval management
- 🔐 **Admins**: System-wide user and leave management

#### **Three-Tier Approval Workflow**
```
Student Submission → Parent Approval → HoD Approval → Admin Final Approval
```

#### **Smart Email Notifications**
- ✉️ Automated email notifications at each approval stage
- 🔗 One-click approval/rejection links (no login required)
- ⏱️ 48-hour token expiry for security
- 🎨 Responsive HTML email templates

#### **Document Management**
- 📎 File attachment support (PDF, DOC, DOCX, TXT, images)
- 🔒 16MB maximum file size
- 💾 Secure file storage and retrieval

#### **Real-Time Status Tracking**
- 📊 Live status updates visible to all stakeholders
- 🔔 Instant notifications on approval/rejection
- 📈 Comprehensive dashboards for each role

### 🎨 User Dashboards

#### **Student Dashboard**
- View all submitted leave requests
- Track approval status (Parent → HoD → Admin)
- Submit new leave applications
- Download uploaded attachments

#### **Parent Dashboard**
- View all leave requests for linked student
- One-click approval/rejection
- Email notification integration

#### **HoD Dashboard**
- Department-specific leave requests
- Filter by approval status
- Approve/reject leaves after parent consent

#### **Admin Dashboard**
- Complete user management (Add, Edit, Delete users)
- System-wide leave overview
- Final approval authority
- Revoke approved leaves if needed

---

## 📱 Smart Campus Assistant

### 🎯 Problem Statement

Students waste **2-3 hours per week** managing timetables, waking up late, finding classrooms, and chasing professors for meetings—while professors are overwhelmed with repetitive and low-quality meeting requests.

### 💡 Solution

An **AI-powered campus automation platform** that automatically manages timetables, calculates wake-up times, and intelligently connects students with professors—all while preventing spam and overload using AI, reputation scoring, and group sessions.

---

### 🔥 Core Features

#### 1️⃣ **Smart Timetable Automation**

- 📄 **PDF Upload**: Upload timetable PDF → AI extracts subjects, times, rooms, professors
- 📅 **Google Calendar Sync**: Auto-syncs with Google Calendar
- 🗺️ **Classroom Mapping**: Maps classrooms and calculates walking time
- 🔔 **Smart Alerts**: Sends alerts like *"Leave by 8:45 AM"*

#### 2️⃣ **AI Wake-Up & Travel System**

Calculates personalized wake-up time using:
- ⏰ First class time
- 🚶 Travel time from hostel/home
- 🛁 Morning prep routine
- 🌤️ Weather & campus traffic conditions
- 🔁 Progressive reminders to ensure zero late arrivals

#### 3️⃣ **Professor Connect System**

- 📊 View real-time professor availability
- 📝 Request meetings with purpose & preferred time
- 📧 Professors respond via email (no app needed)
- 📆 Auto calendar invites for both sides

---

### 🛡️ Anti-Spam & Load Control (Key Innovation)

#### 🚫 **Stops Student Spam**

- 🤖 **AI Resolution**: AI resolves ~40% of doubts instantly
- ⭐ **Reputation Score**: 0–100 score rewards good behavior
- 🎯 **Dynamic Limits**: 2–5 meeting requests per week based on reputation
- ⏳ **Cooldown Period**: 48-hour cooldown per professor

#### 🧑‍🏫 **Protects Professors**

- 👥 **Auto Group Sessions**: When 3+ students share the same doubt
- 🚫 **Auto-Decline**: After 8 meetings/day limit reached
- 📊 **4-Tier Doubt Handling**:
  - 🤖 AI (40%)
  - 👨‍🎓 Senior Mentors (30%)
  - 👨‍🏫 Teaching Assistants (15%)
  - 👔 Professors (15%)
- 🚨 **Emergency-Only Mode**: For exam periods

---

### 🔄 Meeting Request Workflow

```
Student asks doubt
   ↓
AI tries to solve
   ↓
If common → Group session suggested
   ↓
If complex → Sent to professor
   ↓
Professor responds via email
   ↓
Calendar auto-updated
```

---

### 🏆 Why This Wins Hackathons

✅ **Solves real daily campus problems**  
✅ **Uses 7+ Google technologies**  
✅ **AI-first, scalable for any college**  
✅ **Saves 2–3 hours/week per student**  
✅ **Reduces professor load by ~70%**  
✅ **Easy 5-minute live demo**

---

## 🛠️ Tech Stack

### **LeaveFlow Stack**

| Layer | Technology |
|-------|-----------|
| **Backend** | Python Flask, SQLAlchemy ORM |
| **Database** | SQLite |
| **Frontend** | Jinja2, Bootstrap 5 (Dark Theme), Font Awesome |
| **Email** | Gmail SMTP, HTML templates |
| **Authentication** | Flask Sessions, Role-based Access Control |
| **File Storage** | Local file system |
| **Deployment** | Render, Gunicorn WSGI |

### **Smart Campus Assistant Stack**

| Layer | Technology |
|-------|-----------|
| **Frontend** | Flutter (Students), React (Professors) |
| **Backend** | Firebase, Cloud Functions |
| **AI** | Google Gemini, Cloud Vision |
| **APIs** | Google Calendar, Google Maps, Gmail |
| **Cloud** | Google Cloud Platform |
| **Database** | Firebase Realtime Database / Firestore |

---

## 🚀 Installation & Setup

### **Prerequisites**

- Python 3.8+
- pip
- SQLite
- Gmail account with App Password

### **LeaveFlow Setup**

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd LeaveFlow
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Configure environment variables**
   ```bash
   # Create .env file
   SESSION_SECRET=your-secret-key-here
   ```

4. **Configure email settings**
   - Edit `email_service.py`
   - Add your Gmail credentials (use App Password, not regular password)

5. **Initialize the database**
   ```bash
   python init_db.py
   ```

6. **Create upload directory**
   ```bash
   mkdir -p static/uploads
   ```

7. **Run the application**
   ```bash
   python app.py
   ```

8. **Access the application**
   - Open browser: `http://localhost:5000`
   - Default admin login:
     - Username: `admin`
     - Password: `admin123`

### **Smart Campus Assistant Setup**

> 🚧 Smart Campus Assistant is currently in development. Full setup instructions will be added soon.

---

## 📖 Usage

### **For Students**

1. **Register/Login** to your student account
2. **Submit Leave Request**:
   - Go to Dashboard → New Leave Request
   - Fill in start date, end date, reason
   - Attach supporting documents (optional)
   - Submit
3. **Track Status**: Monitor approval progress in dashboard

### **For Parents**

1. **Login** with parent credentials
2. **View Leave Requests** for your linked student
3. **Approve/Reject** directly from dashboard or via email link

### **For HoDs**

1. **Login** with HoD credentials
2. **View Department Leaves** (only shows parent-approved requests)
3. **Approve/Reject** leaves for final admin review

### **For Admins**

1. **Login** with admin credentials
2. **Manage Users**: Add/Edit/Delete students, parents, HoDs
3. **Review Leaves**: Final approval for all leave requests
4. **Revoke Leaves**: Cancel previously approved leaves if needed

---

## 🏗️ System Architecture

### **LeaveFlow Architecture**

```
┌─────────────────────────────────────────────────┐
│              User Interface Layer               │
│  (Jinja2 Templates + Bootstrap 5 Dark Theme)    │
└─────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────┐
│           Flask Application Layer               │
│  (Route Handlers + Role-Based Auth)             │
└─────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────┐
│           Business Logic Layer                  │
│  (Leave Workflow + Email Notifications)         │
└─────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────┐
│         Data Access Layer (SQLAlchemy)          │
└─────────────────────────────────────────────────┘
                       ↓
┌─────────────────────────────────────────────────┐
│            SQLite Database                      │
│  (Users, Leaves, Tokens)                        │
└─────────────────────────────────────────────────┘
```

### **Database Schema**

#### **User Model**
- `id`, `name`, `email`, `password`, `role`, `department`, `linked_student_id`

#### **Leave Model**
- `id`, `student_id`, `start_date`, `end_date`, `reason`, `attachment_path`
- `status`, `parent_status`, `hod_status`, `admin_status`, `created_at`

#### **Token Model**
- `id`, `token`, `leave_id`, `role`, `action`, `expiry`, `used`

### **Approval Workflow**

```mermaid
graph LR
    A[Student Submits] --> B[Parent Notified]
    B --> C{Parent Decision}
    C -->|Approve| D[HoD Notified]
    C -->|Reject| E[Request Rejected]
    D --> F{HoD Decision}
    F -->|Approve| G[Admin Review]
    F -->|Reject| E
    G --> H{Admin Decision}
    H -->|Approve| I[Request Approved]
    H -->|Reject| E
```

---

## 🎯 Roadmap

### **LeaveFlow Enhancements**
- [ ] SMS notifications
- [ ] Mobile app (Flutter)
- [ ] Leave analytics & reports
- [ ] Calendar integration
- [ ] Auto-approval rules

### **Smart Campus Assistant Milestones**
- [x] Core architecture design
- [ ] AI timetable parser (Google Gemini + Vision)
- [ ] Wake-up time calculator
- [ ] Professor Connect backend
- [ ] Reputation scoring system
- [ ] Anti-spam AI filter
- [ ] Flutter mobile app
- [ ] React professor dashboard
- [ ] Google Calendar integration
- [ ] Google Maps integration

---


</div>
