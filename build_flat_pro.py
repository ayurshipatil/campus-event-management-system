import os

PROJECT_NAME = "campus_portal_flat"

# Define only two main directories
folders = ["templates", "static"]

files = {
    "requirements.txt": "Flask==3.0.0\nFlask-SQLAlchemy==3.1.1\nFlask-Login==0.6.3\nPyMySQL==1.1.0\ncryptography==41.0.4\n",
    
    "config.py": """import os
class Config:
    SECRET_KEY = 'campus-secret-key'
    # CHANGE 'password' TO YOUR ACTUAL MYSQL PASSWORD
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:password@localhost/campus_portal_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
""",

    "models.py": """from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), nullable=False) # Student, Organizer, Admin

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Venue(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    building = db.Column(db.String(100))
    capacity = db.Column(db.Integer)

class Event(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    category = db.Column(db.String(50))
    description = db.Column(db.Text)
    date = db.Column(db.Date, nullable=False)
    time = db.Column(db.Time, nullable=False)
    max_capacity = db.Column(db.Integer)
    status = db.Column(db.String(20), default='Open')
    venue_id = db.Column(db.Integer, db.ForeignKey('venue.id'))
    organizer_id = db.Column(db.Integer, db.ForeignKey('user.id'))

class Registration(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'))
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'))

class Equipment(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, default=0)

class EquipmentRequest(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    event_id = db.Column(db.Integer, db.ForeignKey('event.id'))
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.id'))
    status = db.Column(db.String(20), default='Pending') # Approved, Rejected
""",

    "app.py": """from flask import Flask, render_template, redirect, url_for, request, flash, jsonify
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import Config
from models import db, User, Event, Venue, Registration, Equipment, EquipmentRequest
from datetime import datetime

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)

@login_manager.user_loader
def load_user(id):
    return User.query.get(int(id))

# --- AUTH ROUTES ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(email=request.form.get('email')).first()
        if user and user.check_password(request.form.get('password')):
            login_user(user)
            return redirect(url_for('dashboard'))
        flash('Invalid Email or Password')
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        user = User(name=request.form.get('name'), email=request.form.get('email'), role=request.form.get('role'))
        user.set_password(request.form.get('password'))
        db.session.add(user)
        db.session.commit()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('login'))

# --- CORE LOGIC ---
@app.route('/')
@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'Admin':
        users_count = User.query.count()
        events_count = Event.query.count()
        return render_template('admin_dashboard.html', u_count=users_count, e_count=events_count)
    
    elif current_user.role == 'Organizer':
        my_events = Event.query.filter_by(organizer_id=current_user.id).all()
        return render_template('organizer_dashboard.html', events=my_events)
    
    else:
        all_events = Event.query.filter_by(status='Open').all()
        return render_template('student_dashboard.html', events=all_events)

@app.route('/event/register/<int:event_id>', methods=['POST'])
@login_required
def register_event(event_id):
    event = Event.query.get_or_404(event_id)
    # Check if already registered
    exists = Registration.query.filter_by(event_id=event_id, student_id=current_user.id).first()
    if not exists:
        reg = Registration(event_id=event_id, student_id=current_user.id)
        db.session.add(reg)
        db.session.commit()
        flash('Successfully registered for ' + event.name)
    return redirect(url_for('dashboard'))

# --- API ---
@app.route('/api/events')
def api_events():
    events = Event.query.all()
    return jsonify([{'id': e.id, 'name': e.name, 'status': e.status} for e in events])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
""",

    "templates/base.html": """<!DOCTYPE html>
<html>
<head>
    <title>Campus Portal</title>
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
    <nav class="navbar navbar-expand-lg navbar-dark bg-dark mb-4">
        <div class="container">
            <a class="navbar-brand" href="/">Campus Portal</a>
            <div class="navbar-nav ms-auto">
                {% if current_user.is_authenticated %}
                    <a class="nav-link" href="/logout">Logout ({{ current_user.name }})</a>
                {% else %}
                    <a class="nav-link" href="/login">Login</a>
                    <a class="nav-link" href="/register">Register</a>
                {% endif %}
            </div>
        </div>
    </nav>
    <div class="container">
        {% with messages = get_flashed_messages() %}
            {% for m in messages %}<div class="alert alert-info">{{ m }}</div>{% endfor %}
        {% endwith %}
        {% block content %}{% endblock %}
    </div>
</body>
</html>""",

    "templates/login.html": """{% extends "base.html" %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-4 card p-4">
        <h2 class="text-center">Login</h2>
        <form method="POST">
            <input name="email" type="email" class="form-control mb-2" placeholder="Email" required>
            <input name="password" type="password" class="form-control mb-2" placeholder="Password" required>
            <button class="btn btn-primary w-100">Login</button>
        </form>
    </div>
</div>
{% endblock %}""",

    "templates/register.html": """{% extends "base.html" %}
{% block content %}
<div class="row justify-content-center">
    <div class="col-md-4 card p-4">
        <h2 class="text-center">Register</h2>
        <form method="POST">
            <input name="name" class="form-control mb-2" placeholder="Name" required>
            <input name="email" type="email" class="form-control mb-2" placeholder="Email" required>
            <input name="password" type="password" class="form-control mb-2" placeholder="Password" required>
            <select name="role" class="form-control mb-2">
                <option value="Student">Student</option>
                <option value="Organizer">Organizer</option>
                <option value="Admin">Admin</option>
            </select>
            <button class="btn btn-success w-100">Sign Up</button>
        </form>
    </div>
</div>
{% endblock %}""",

    "templates/admin_dashboard.html": """{% extends "base.html" %}
{% block content %}
<h1>Admin Dashboard</h1>
<div class="row">
    <div class="col-md-4"><div class="card p-3">Users: {{ u_count }}</div></div>
    <div class="col-md-4"><div class="card p-3">Events: {{ e_count }}</div></div>
</div>
{% endblock %}""",

    "templates/organizer_dashboard.html": """{% extends "base.html" %}
{% block content %}
<h1>Organizer Dashboard</h1>
<h3>Your Events</h3>
<ul class="list-group">
    {% for e in events %}
        <li class="list-group-item">{{ e.name }} - {{ e.status }}</li>
    {% endfor %}
</ul>
{% endblock %}""",

    "templates/student_dashboard.html": """{% extends "base.html" %}
{% block content %}
<h1>Student Dashboard</h1>
<h3>Available Events</h3>
<div class="row">
    {% for e in events %}
    <div class="col-md-4">
        <div class="card p-3 mb-3">
            <h5>{{ e.name }}</h5>
            <form action="/event/register/{{ e.id }}" method="POST">
                <button class="btn btn-sm btn-primary">Register</button>
            </form>
        </div>
    </div>
    {% endfor %}
</div>
{% endblock %}""",
}

print("Building project...")
os.makedirs(PROJECT_NAME, exist_ok=True)
os.chdir(PROJECT_NAME)

for f in folders:
    os.makedirs(f, exist_ok=True)

for path, content in files.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

print("Project Built Successfully!")