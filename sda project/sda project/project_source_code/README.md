# Smart Hospital Report Test Management System

A comprehensive web-based hospital management system built with Flask that streamlines medical test request workflows, billing operations, and laboratory report management.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.1.2-green.svg)
![SQLite](https://img.shields.io/badge/Database-SQLite-lightgrey.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [User Roles](#user-roles)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Usage](#usage)
- [Database Schema](#database-schema)
- [Project Structure](#project-structure)
- [Default Credentials](#default-credentials)
- [API Routes](#api-routes)
- [Contributing](#contributing)
- [License](#license)

## 🏥 Overview

The Smart Hospital Report Test Management System is designed to digitize and automate the complete lifecycle of medical test management in healthcare facilities. The system facilitates seamless communication between doctors, patients, laboratory technicians, and administrators while maintaining comprehensive records and automated billing.

### Key Objectives

- **Streamline Operations**: Automate test request workflows from prescription to result delivery
- **Enhance Communication**: Real-time notifications for all stakeholders
- **Secure Data Management**: Role-based access control with encrypted password storage
- **Financial Tracking**: Integrated billing system with payment status monitoring
- **Audit Trail**: Complete test history and consultation records

## ✨ Features

### Core Functionality

- 🔐 **Secure Authentication**: Password hashing with role-based access control
- 👥 **Multi-Role Support**: Admin, Doctor, Patient, and Lab Technician roles
- 📝 **Consultation Management**: Record diagnoses, treatment notes, and test prescriptions
- 🧪 **Test Request Workflow**: Complete lifecycle from request to result delivery
- 💰 **Billing Integration**: Automated billing generation with payment tracking
- 📊 **Laboratory Management**: Test result entry with remarks and quality notes
- 🔔 **Real-time Notifications**: Automated alerts for test status updates
- 📈 **Patient History**: Complete medical test records and consultation history
- 👤 **Profile Management**: User profile updates with demographic information
- 🔍 **Search Functionality**: Patient lookup by username for doctors

### Advanced Features

- **Test Type Management**: Configurable test types with dynamic pricing
- **Payment Processing**: Credit card payment simulation
- **Report Viewing**: Detailed test reports accessible to authorized users
- **User Management**: Admin dashboard for creating and managing users
- **Dashboard Analytics**: System statistics and performance indicators

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Web Browser (Client)                    │
└─────────────────────┬───────────────────────────────────────┘
                      │
                      │ HTTP/HTTPS
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                Flask Application Server                      │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           Flask-Login (Authentication)               │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Route Handlers & Views                  │  │
│  │  • Auth Routes   • Dashboards   • API Endpoints      │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │              Business Logic Layer                    │  │
│  │  • Notifications  • Billing  • Workflow Management   │  │
│  └──────────────────────────────────────────────────────┘  │
│  ┌──────────────────────────────────────────────────────┐  │
│  │           SQLAlchemy ORM (Data Access)               │  │
│  └──────────────────────────────────────────────────────┘  │
└─────────────────────┬───────────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────────┐
│                   SQLite Database                            │
│  • Users  • TestRequests  • Billing  • Notifications        │
└─────────────────────────────────────────────────────────────┘
```

## 👥 User Roles

### 1. **Admin**
- Create and manage all user accounts (Doctors, Lab Techs, Patients)
- View system-wide statistics and analytics
- Delete users (except self)
- Monitor overall system performance

### 2. **Doctor**
- Search for patients by username
- View complete patient test history
- Record consultations with diagnoses and treatment notes
- Prescribe medical tests
- View test results and reports
- Receive notifications when test results are ready

### 3. **Patient**
- Register and create accounts
- View prescribed tests and their status
- Make payments for test requests
- Access completed test reports
- Receive notifications for prescriptions and results
- Update profile information (age, gender, password)

### 4. **Lab Technician**
- View pending tests (paid status)
- Enter test results with detailed remarks
- Complete test processing
- Trigger automatic notifications to doctors and patients

## 🛠️ Technology Stack

### Backend
- **Flask 3.1.2**: Lightweight WSGI web application framework
- **Flask-SQLAlchemy 3.1.1**: ORM for database operations
- **Flask-Login 0.6.3**: User session management and authentication
- **Werkzeug 3.1.5**: Password hashing and security utilities
- **SQLAlchemy 2.0.45**: Database toolkit and ORM

### Frontend
- **Jinja2 3.1.6**: Template engine for dynamic HTML generation
- **HTML5/CSS3**: Responsive user interface
- **Bootstrap** (implied from base template): UI component library

### Database
- **SQLite**: Embedded relational database for development

### Additional Dependencies
- **Blinker 1.9.0**: Signal support for Flask
- **Click 8.3.1**: Command-line utilities
- **Colorama 0.4.6**: Cross-platform colored terminal output
- **MarkupSafe 3.0.3**: Safe string handling for templates

## 📥 Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Step-by-Step Setup

1. **Clone or Download the Repository**

```bash
cd "d:\Work\Smart Hospital Report Test Management System"
```

2. **Create a Virtual Environment**

```bash
python -m venv venv
```

3. **Activate the Virtual Environment**

**Windows:**
```bash
venv\Scripts\activate
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

4. **Install Dependencies**

```bash
pip install -r requirements.txt
```

5. **Initialize the Database**

The database will be automatically initialized when you first run the application. It will create:
- Database tables
- Default test types (Blood Test, X-Ray, MRI)
- Sample users for each role

6. **Run the Application**

```bash
python app.py
```

7. **Access the Application**

Open your web browser and navigate to:
```
http://127.0.0.1:5000
```

## 🚀 Usage

### First Time Setup

1. Start the application using `python app.py`
2. The system will automatically create the database (`instance/hospital.db`)
3. Default users will be created for testing

### Workflow Example

#### Doctor Prescribing a Test

1. Log in as a doctor
2. Search for a patient by username
3. Record a consultation with diagnosis and treatment notes
4. Select a test type to prescribe
5. System creates test request and billing record
6. Patient receives notification

#### Patient Paying for Test

1. Log in as a patient
2. View prescribed tests in dashboard
3. Click "Pay Now" for pending tests
4. System updates billing status
5. Test becomes available for lab processing

#### Lab Technician Processing Test

1. Log in as a lab technician
2. View all paid tests awaiting processing
3. Enter test results and remarks
4. Complete the test
5. System notifies patient and doctor

#### Viewing Reports

1. Patients and doctors can view completed test reports
2. Reports include all test details, results, and lab remarks
3. Consultation context is linked to test requests

## 📊 Database Schema

### User
- `id`: Primary key
- `username`: Unique username
- `password`: Hashed password
- `role`: Admin | Doctor | Patient | LabTech
- `age`: Optional patient demographic
- `gender`: Optional patient demographic

### TestType
- `id`: Primary key
- `name`: Test name (e.g., Blood Test, X-Ray, MRI)
- `cost`: Test cost in currency units

### Consultation
- `id`: Primary key
- `doctor_id`: Foreign key to User
- `patient_id`: Foreign key to User
- `diagnosis`: Diagnosis text
- `treatment_notes`: Treatment recommendations
- `consultation_date`: Timestamp

### TestRequest
- `id`: Primary key
- `patient_id`: Foreign key to User
- `doctor_id`: Foreign key to User
- `test_type_id`: Foreign key to TestType
- `consultation_id`: Optional link to Consultation
- `lab_tech_id`: Optional assignment to lab technician
- `status`: Pending | Paid | Completed
- `result`: Test result text
- `remarks`: Lab technician remarks
- `report_date`: Completion timestamp

### Billing
- `id`: Primary key
- `test_request_id`: Foreign key to TestRequest (one-to-one)
- `amount`: Billing amount
- `payment_method`: Payment method used
- `payment_status`: Pending | Paid
- `transaction_date`: Payment timestamp

### Notification
- `id`: Primary key
- `user_id`: Foreign key to User
- `message`: Notification message
- `is_read`: Boolean flag
- `created_at`: Timestamp

## 📁 Project Structure

```
Smart Hospital Report Test Management System/
├── app.py                      # Main application file with routes and models
├── requirements.txt            # Python dependencies
├── .gitignore                 # Git ignore rules
├── README.md                  # This file
├── instance/
│   └── hospital.db            # SQLite database (created at runtime)
├── templates/                 # Jinja2 HTML templates
│   ├── base.html             # Base template with navigation
│   ├── index.html            # Landing page
│   ├── login.html            # Login page
│   ├── register.html         # Patient registration
│   ├── admin_dashboard.html  # Admin control panel
│   ├── doctor_dashboard.html # Doctor workspace
│   ├── patient_dashboard.html # Patient portal
│   ├── lab_dashboard.html    # Lab technician interface
│   ├── profile.html          # User profile management
│   ├── notifications.html    # Notification center
│   └── report.html           # Test report viewer
├── static/                    # Static assets (CSS, JS, images)
└── venv/                      # Virtual environment (not tracked)
```

## 🔑 Default Credentials

For testing purposes, the following users are created automatically:

| Role          | Username  | Password  |
|---------------|-----------|-----------|
| Admin         | admin     | password  |
| Doctor        | doctor    | password  |
| Patient       | patient   | password  |
| Lab Technician| labtech   | password  |

> ⚠️ **Security Warning**: Change these default credentials in production environments!

## 🌐 API Routes

### Authentication Routes
- `GET/POST /login` - User login
- `GET/POST /register` - Patient registration
- `GET /logout` - User logout

### Dashboard Routes
- `GET /dashboard` - Role-based dashboard redirect
- `GET/POST /admin` - Admin dashboard with user management
- `GET/POST /doctor` - Doctor dashboard with patient search
- `GET /lab` - Lab technician dashboard
- `GET /patient` - Patient dashboard

### Functional Routes
- `GET/POST /profile` - User profile management
- `GET /notifications` - View and mark notifications as read
- `GET /delete_user/<id>` - Admin: Delete user account
- `POST /complete_test/<id>` - Lab: Complete test with results
- `GET/POST /pay/<id>` - Patient: Pay for test request
- `GET /report/<id>` - View detailed test report

### Public Routes
- `GET /` - Landing page

## 🔒 Security Features

- **Password Hashing**: Werkzeug's `generate_password_hash` with PBKDF2
- **Session Management**: Flask-Login for secure session handling
- **CSRF Protection**: Built-in Flask secret key mechanism
- **Role-Based Access Control**: Route decorators enforce role requirements
- **SQL Injection Prevention**: SQLAlchemy ORM parameterized queries

## 🧪 Testing

### Manual Testing Workflow

1. **Admin Operations**
   - Log in as admin
   - Create new users for each role
   - View system statistics
   - Test user deletion

2. **Doctor Workflow**
   - Search for patients
   - Record consultations
   - Prescribe tests
   - View test results

3. **Patient Workflow**
   - Register new account
   - View prescribed tests
   - Make payments
   - Access test reports

4. **Lab Workflow**
   - View pending tests
   - Enter test results
   - Complete test processing

## 🔧 Configuration

### Environment Variables (Recommended for Production)

Create a `.env` file (not tracked by git):

```env
SECRET_KEY=your-secret-key-here
SQLALCHEMY_DATABASE_URI=sqlite:///hospital.db
FLASK_ENV=production
```

Update `app.py` to load environment variables:

```python
import os
from dotenv import load_dotenv

load_dotenv()
app.secret_key = os.getenv('SECRET_KEY', 'dev_secret_key')
```

### Database Migration

For production, consider using Flask-Migrate:

```bash
pip install Flask-Migrate
```

## 📈 Future Enhancements

- [ ] Email notifications for test results
- [ ] PDF report generation and download
- [ ] Advanced search filters and analytics
- [ ] Appointment scheduling system
- [ ] Medical inventory management
- [ ] Multi-hospital support
- [ ] REST API for mobile applications
- [ ] Integration with external lab systems
- [ ] Prescription management module
- [ ] Insurance claim processing

## 🐛 Known Issues

- Static folder is empty (CSS/JS files need to be added)
- No email integration for notifications
- Payment processing is simulated (no real payment gateway)
- No file upload support for test attachments

## 🤝 Contributing

Contributions are welcome! Please follow these guidelines:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### Code Style

- Follow PEP 8 guidelines for Python code
- Use meaningful variable and function names
- Add comments for complex logic
- Write docstrings for functions and classes

## 📝 License

This project is licensed under the MIT License - see below for details:

```
MIT License

Copyright (c) 2026 Smart Hospital Report Test Management System

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## 📞 Support

For questions, issues, or suggestions:

- Open an issue in the repository
- Contact the development team
- Check existing documentation

## 🙏 Acknowledgments

- Flask community for excellent documentation
- SQLAlchemy team for robust ORM
- Bootstrap for UI components
- All contributors and testers

---

**Version**: 1.0.0  
**Last Updated**: January 2026  
**Status**: Active Development

Made with ❤️ for better healthcare management
