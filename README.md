# Campus Event Management System

## Overview

Campus Event Management System is a web-based application that helps educational institutions organize, manage, and track campus events efficiently. The platform allows students, organizers, and administrators to interact through a centralized system for event creation, registration, and management.

## Features

* User Authentication and Authorization
* Student, Organizer, and Admin Roles
* Event Creation and Management
* Event Registration System
* Secure Password Storage
* MySQL Database Integration
* Responsive Web Interface
* Dashboard for Event Tracking
* User Management

## Tech Stack

### Backend

* Python
* Flask
* Flask-SQLAlchemy
* Flask-Login

### Database

* MySQL

### Frontend

* HTML
* CSS
* JavaScript

### Additional Libraries

* PyMySQL
* Cryptography

## Project Structure

```text
campus_event_management/
│
├── app.py
├── config.py
├── routes.py
├── decorators.py
├── schema.sql
├── requirements.txt
└── templates/
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/ayurshipatil/campus-event-management.git
cd campus-event-management
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

**macOS/Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Configure MySQL database credentials in `config.py`.

6. Create the database and import `schema.sql`.

7. Run the application:

```bash
python app.py
```

## Future Enhancements

* Email Notifications
* Event Approval Workflow
* QR Code Based Attendance
* Event Analytics Dashboard
* Mobile Application Support
* Online Certificate Generation

## Learning Outcomes

This project demonstrates:

* Flask Web Development
* Database Design and Integration
* Authentication and Authorization
* CRUD Operations
* MVC-Based Application Structure
* Full-Stack Development Fundamentals

## Author

Ayurshi Patil

## License

This project is developed for educational and learning purposes.
