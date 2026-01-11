from app import db
from datetime import datetime

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(100), nullable=False)  # Plain text as specified
    role = db.Column(db.String(20), nullable=False)  # admin, hod, parent, student
    department = db.Column(db.String(100), nullable=True)
    linked_student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
    
    # Relationship for parents linked to students
    linked_student = db.relationship('User', remote_side=[id], backref='parents')

class Leave(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    reason = db.Column(db.Text, nullable=False)
    attachment_path = db.Column(db.String(255), nullable=True)
    status = db.Column(db.String(20), default='pending')  # pending, approved, rejected, revoked
    parent_status = db.Column(db.String(20), default='pending')
    hod_status = db.Column(db.String(20), default='pending')
    admin_status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship to student
    student = db.relationship('User', backref='leaves')

class Token(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    token = db.Column(db.String(255), unique=True, nullable=False)
    leave_id = db.Column(db.Integer, db.ForeignKey('leave.id'), nullable=False)
    role = db.Column(db.String(20), nullable=False)  # parent, hod
    action = db.Column(db.String(20), nullable=False)  # approve, reject
    expiry = db.Column(db.DateTime, nullable=False)
    used = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationship to leave
    leave = db.relationship('Leave', backref='tokens')
