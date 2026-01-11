from app import db
from models import User, Leave
from datetime import datetime, date, timedelta

def initialize_database():
    """Initialize database with sample data if it's empty"""
    
    # Check if admin user already exists
    admin = User.query.filter_by(role='admin').first()
    if admin:
        print("Database already initialized")
        return
    
    print("Initializing database with sample data...")
    
    # Create Admin
    admin = User(
        name='admin',
        email='admin@example.com',
        password='admin123',
        role='admin',
        department=''
    )
    db.session.add(admin)
    
    # Create HoD
    hod = User(
        name='Dr. Smith',
        email='hod.cs@example.com',
        password='hod123',
        role='hod',
        department='Computer Science'
    )
    db.session.add(hod)
    
    # Create Students
    student1 = User(
        name='John Doe',
        email='john.doe@example.com',
        password='student123',
        role='student',
        department='Computer Science'
    )
    
    student2 = User(
        name='Jane Smith',
        email='jane.smith@example.com',
        password='student123',
        role='student',
        department='Computer Science'
    )
    
    student3 = User(
        name='Bob Johnson',
        email='bob.johnson@example.com',
        password='student123',
        role='student',
        department='Computer Science'
    )
    
    db.session.add_all([student1, student2, student3])
    db.session.commit()  # Commit to get IDs
    
    # Create Parent (linked to student1)
    parent = User(
        name='John Doe Sr.',
        email='parent.doe@example.com',
        password='parent123',
        role='parent',
        department='',
        linked_student_id=student1.id
    )
    db.session.add(parent)
    
    # Create sample leave requests
    today = date.today()
    
    # Sample leave 1 - Recent pending leave
    leave1 = Leave(
        student_id=student1.id,
        start_date=today + timedelta(days=5),
        end_date=today + timedelta(days=7),
        reason='Medical appointment and recovery',
        status='pending',
        parent_status='pending',
        hod_status='pending',
        admin_status='pending',
        created_at=datetime.now() - timedelta(hours=2)
    )
    
    # Sample leave 2 - Approved leave
    leave2 = Leave(
        student_id=student2.id,
        start_date=today - timedelta(days=10),
        end_date=today - timedelta(days=8),
        reason='Family function attendance',
        status='approved',
        parent_status='approved',
        hod_status='approved',
        admin_status='approved',
        created_at=datetime.now() - timedelta(days=15)
    )
    
    # Sample leave 3 - Rejected leave
    leave3 = Leave(
        student_id=student3.id,
        start_date=today + timedelta(days=1),
        end_date=today + timedelta(days=3),
        reason='Personal work',
        status='rejected',
        parent_status='rejected',
        hod_status='pending',
        admin_status='pending',
        created_at=datetime.now() - timedelta(hours=5)
    )
    
    db.session.add_all([leave1, leave2, leave3])
    db.session.commit()
    
    print("Database initialized successfully!")
    print("Sample accounts created:")
    print("- Admin: username='admin', password='admin123'")
    print("- HoD: username='Dr. Smith', password='hod123'")
    print("- Parent: username='John Doe Sr.', password='parent123'")
    print("- Students: 'John Doe', 'Jane Smith', 'Bob Johnson' with password='student123'")
