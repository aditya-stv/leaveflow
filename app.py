import os
import logging
import secrets
from datetime import datetime, timedelta
from flask import Flask, render_template, request, redirect, url_for, flash, session, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.middleware.proxy_fix import ProxyFix
from werkzeug.utils import secure_filename
from werkzeug.security import generate_password_hash, check_password_hash
from email_service import send_approval_email

# Configure logging
logging.basicConfig(level=logging.DEBUG)

class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# Create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "your-secret-key-here")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)

# Configure the database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}

# File upload configuration
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
ALLOWED_EXTENSIONS = {'txt', 'pdf', 'png', 'jpg', 'jpeg', 'gif', 'doc', 'docx'}

# Initialize the app with the extension
db.init_app(app)

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def login_required(role=None):
    def decorator(f):
        def decorated_function(*args, **kwargs):
            if 'user_id' not in session:
                flash('Please log in to access this page.', 'error')
                return redirect(url_for('login'))
            
            if role and session.get('role') != role:
                flash('Access denied. Insufficient permissions.', 'error')
                return redirect(url_for('login'))
            
            return f(*args, **kwargs)
        decorated_function.__name__ = f.__name__
        return decorated_function
    return decorator

@app.route('/')
def index():
    if 'user_id' in session:
        role = session.get('role')
        if role == 'admin':
            return redirect(url_for('admin_dashboard'))
        elif role == 'student':
            return redirect(url_for('student_dashboard'))
        elif role == 'hod':
            return redirect(url_for('hod_dashboard'))
        elif role == 'parent':
            return redirect(url_for('parent_dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        from models import User
        user = User.query.filter_by(name=username).first()
        
        if user and user.password == password:  # Plain text password as specified
            session['user_id'] = user.id
            session['role'] = user.role
            session['name'] = user.name
            flash(f'Welcome, {user.name}!', 'success')
            
            # Redirect based on role
            if user.role == 'admin':
                return redirect(url_for('admin_dashboard'))
            elif user.role == 'student':
                return redirect(url_for('student_dashboard'))
            elif user.role == 'hod':
                return redirect(url_for('hod_dashboard'))
            elif user.role == 'parent':
                return redirect(url_for('parent_dashboard'))
        else:
            flash('Invalid username or password', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('login'))

@app.route('/admin')
@login_required('admin')
def admin_dashboard():
    from models import User, Leave
    users = User.query.all()
    leaves = Leave.query.order_by(Leave.id.desc()).all()
    return render_template('admin_dashboard.html', users=users, leaves=leaves)

@app.route('/admin/add_user', methods=['GET', 'POST'])
@login_required('admin')
def add_user():
    if request.method == 'POST':
        from models import User
        
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        role = request.form['role']
        department = request.form.get('department', '')
        linked_student_id = request.form.get('linked_student_id')
        
        # Convert empty string to None for linked_student_id
        if linked_student_id == '':
            linked_student_id = None
        
        user = User(
            name=name,
            email=email,
            password=password,
            role=role,
            department=department,
            linked_student_id=linked_student_id
        )
        
        try:
            db.session.add(user)
            db.session.commit()
            flash(f'User {name} added successfully!', 'success')
            return redirect(url_for('admin_dashboard'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding user: {str(e)}', 'error')
    
    from models import User
    students = User.query.filter_by(role='student').all()
    return render_template('add_user.html', students=students)

@app.route('/admin/edit_user/<int:user_id>', methods=['GET', 'POST'])
@login_required('admin')
def edit_user(user_id):
    from models import User
    user = User.query.get_or_404(user_id)
    
    if request.method == 'POST':
        user.name = request.form['name']
        user.email = request.form['email']
        user.password = request.form['password']
        user.role = request.form['role']
        user.department = request.form.get('department', '')
        
        linked_student_id = request.form.get('linked_student_id')
        user.linked_student_id = linked_student_id if linked_student_id else None
        
        try:
            db.session.commit()
            flash(f'User {user.name} updated successfully!', 'success')
            return redirect(url_for('admin_dashboard'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating user: {str(e)}', 'error')
    
    students = User.query.filter_by(role='student').all()
    return render_template('edit_user.html', user=user, students=students)

@app.route('/admin/delete_user/<int:user_id>')
@login_required('admin')
def delete_user(user_id):
    from models import User
    user = User.query.get_or_404(user_id)
    
    if user.role == 'admin':
        flash('Cannot delete admin user!', 'error')
        return redirect(url_for('admin_dashboard'))
    
    try:
        db.session.delete(user)
        db.session.commit()
        flash(f'User {user.name} deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting user: {str(e)}', 'error')
    
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/approve_leave/<int:leave_id>')
@login_required('admin')
def admin_approve_leave(leave_id):
    from models import Leave
    leave = Leave.query.get_or_404(leave_id)
    
    if leave.parent_status == 'approved' and leave.hod_status == 'approved':
        leave.admin_status = 'approved'
        leave.status = 'approved'
        db.session.commit()
        flash('Leave request approved successfully!', 'success')
    else:
        flash('Leave request cannot be approved without parent and HoD approval!', 'error')
    
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/reject_leave/<int:leave_id>')
@login_required('admin')
def admin_reject_leave(leave_id):
    from models import Leave
    leave = Leave.query.get_or_404(leave_id)
    
    leave.admin_status = 'rejected'
    leave.status = 'rejected'
    db.session.commit()
    flash('Leave request rejected.', 'info')
    
    return redirect(url_for('admin_dashboard'))

@app.route('/admin/revoke_leave/<int:leave_id>')
@login_required('admin')
def revoke_leave(leave_id):
    from models import Leave
    leave = Leave.query.get_or_404(leave_id)
    
    leave.status = 'revoked'
    leave.admin_status = 'revoked'
    db.session.commit()
    flash('Leave request revoked successfully!', 'success')
    
    return redirect(url_for('admin_dashboard'))

@app.route('/student')
@login_required('student')
def student_dashboard():
    from models import Leave
    leaves = Leave.query.filter_by(student_id=session['user_id']).order_by(Leave.id.desc()).all()
    return render_template('student_dashboard.html', leaves=leaves)

@app.route('/student/leave/new', methods=['GET', 'POST'])
@login_required('student')
def new_leave():
    if request.method == 'POST':
        from models import Leave, User, Token
        
        start_date = datetime.strptime(request.form['start_date'], '%Y-%m-%d').date()
        end_date = datetime.strptime(request.form['end_date'], '%Y-%m-%d').date()
        reason = request.form['reason']
        
        attachment_path = None
        if 'attachment' in request.files:
            file = request.files['attachment']
            if file and file.filename != '' and allowed_file(file.filename):
                filename = secure_filename(file.filename)
                # Add timestamp to filename to avoid conflicts
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S_')
                filename = timestamp + filename
                file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
                attachment_path = filename
        
        leave = Leave(
            student_id=session['user_id'],
            start_date=start_date,
            end_date=end_date,
            reason=reason,
            attachment_path=attachment_path,
            status='pending',
            parent_status='pending',
            hod_status='pending',
            admin_status='pending'
        )
        
        db.session.add(leave)
        db.session.commit()
        
        # Get student details for email
        student = User.query.get(session['user_id'])
        
        # Find parent
        parent = User.query.filter_by(linked_student_id=student.id).first()
        
        if parent:
            # Generate token for parent approval
            token_value = secrets.token_urlsafe(32)
            expiry = datetime.now() + timedelta(hours=48)
            
            token = Token(
                token=token_value,
                leave_id=leave.id,
                role='parent',
                action='approve',
                expiry=expiry,
                used=False
            )
            db.session.add(token)
            
            # Generate reject token
            reject_token_value = secrets.token_urlsafe(32)
            reject_token = Token(
                token=reject_token_value,
                leave_id=leave.id,
                role='parent',
                action='reject',
                expiry=expiry,
                used=False
            )
            db.session.add(reject_token)
            db.session.commit()
            
            # Send email to parent
            try:
                send_approval_email(parent.email, student.name, leave, token_value, reject_token_value, 'parent')
                flash('Leave request submitted successfully! Parent has been notified.', 'success')
            except Exception as e:
                flash(f'Leave submitted but email notification failed: {str(e)}', 'warning')
        else:
            flash('Leave submitted but no parent found for approval!', 'warning')
        
        return redirect(url_for('student_dashboard'))
    
    from datetime import date
    return render_template('leave_form.html', today=date.today().isoformat())

@app.route('/hod')
@login_required('hod')
def hod_dashboard():
    from models import Leave, User
    # Get current user's department
    current_user = User.query.get(session['user_id'])
    
    # Get leaves for students in the same department
    leaves = db.session.query(Leave).join(User).filter(
        User.department == current_user.department,
        Leave.parent_status == 'approved'
    ).order_by(Leave.id.desc()).all()
    
    return render_template('hod_dashboard.html', leaves=leaves)

@app.route('/hod/approve_leave/<int:leave_id>')
@login_required('hod')
def hod_approve_leave(leave_id):
    from models import Leave, User, Token
    leave = Leave.query.get_or_404(leave_id)
    
    if leave.parent_status == 'approved':
        leave.hod_status = 'approved'
        db.session.commit()
        
        # Notify admin
        admin = User.query.filter_by(role='admin').first()
        if admin:
            flash('Leave approved! Admin has been notified for final approval.', 'success')
        else:
            flash('Leave approved but no admin found!', 'warning')
    else:
        flash('Leave cannot be approved without parent approval!', 'error')
    
    return redirect(url_for('hod_dashboard'))

@app.route('/hod/reject_leave/<int:leave_id>')
@login_required('hod')
def hod_reject_leave(leave_id):
    from models import Leave
    leave = Leave.query.get_or_404(leave_id)
    
    leave.hod_status = 'rejected'
    leave.status = 'rejected'
    db.session.commit()
    flash('Leave request rejected.', 'info')
    
    return redirect(url_for('hod_dashboard'))

@app.route('/parent')
@login_required('parent')
def parent_dashboard():
    from models import Leave, User
    # Get current user
    current_user = User.query.get(session['user_id'])
    
    # Get leaves for linked student
    leaves = []
    if current_user.linked_student_id:
        leaves = Leave.query.filter_by(student_id=current_user.linked_student_id).order_by(Leave.id.desc()).all()
    
    return render_template('parent_dashboard.html', leaves=leaves)

@app.route('/parent/approve_leave/<int:leave_id>')
@login_required('parent')
def parent_approve_leave(leave_id):
    from models import Leave, User, Token
    leave = Leave.query.get_or_404(leave_id)
    
    # Verify this parent is linked to the student
    current_user = User.query.get(session['user_id'])
    if current_user.linked_student_id != leave.student_id:
        flash('Access denied!', 'error')
        return redirect(url_for('parent_dashboard'))
    
    leave.parent_status = 'approved'
    db.session.commit()
    
    # Find HoD for student's department
    student = User.query.get(leave.student_id)
    hod = User.query.filter_by(role='hod', department=student.department).first()
    
    if hod:
        # Generate tokens for HoD
        token_value = secrets.token_urlsafe(32)
        reject_token_value = secrets.token_urlsafe(32)
        expiry = datetime.now() + timedelta(hours=48)
        
        token = Token(
            token=token_value,
            leave_id=leave.id,
            role='hod',
            action='approve',
            expiry=expiry,
            used=False
        )
        reject_token = Token(
            token=reject_token_value,
            leave_id=leave.id,
            role='hod',
            action='reject',
            expiry=expiry,
            used=False
        )
        db.session.add_all([token, reject_token])
        db.session.commit()
        
        # Send email to HoD
        try:
            send_approval_email(hod.email, student.name, leave, token_value, reject_token_value, 'hod')
            flash('Leave approved! HoD has been notified.', 'success')
        except Exception as e:
            flash(f'Leave approved but email notification failed: {str(e)}', 'warning')
    else:
        flash('Leave approved but no HoD found for this department!', 'warning')
    
    return redirect(url_for('parent_dashboard'))

@app.route('/parent/reject_leave/<int:leave_id>')
@login_required('parent')
def parent_reject_leave(leave_id):
    from models import Leave, User
    leave = Leave.query.get_or_404(leave_id)
    
    # Verify this parent is linked to the student
    current_user = User.query.get(session['user_id'])
    if current_user.linked_student_id != leave.student_id:
        flash('Access denied!', 'error')
        return redirect(url_for('parent_dashboard'))
    
    leave.parent_status = 'rejected'
    leave.status = 'rejected'
    db.session.commit()
    flash('Leave request rejected.', 'info')
    
    return redirect(url_for('parent_dashboard'))

@app.route('/approve')
def approve_via_token():
    token_value = request.args.get('token')
    if not token_value:
        return render_template('approval_result.html', 
                             message='Invalid or missing token', 
                             success=False)
    
    from models import Token, Leave, User
    token = Token.query.filter_by(token=token_value, used=False).first()
    
    if not token:
        return render_template('approval_result.html', 
                             message='Invalid or already used token', 
                             success=False)
    
    if datetime.now() > token.expiry:
        return render_template('approval_result.html', 
                             message='This approval link has expired (48 hours)', 
                             success=False)
    
    leave = Leave.query.get(token.leave_id)
    if not leave:
        return render_template('approval_result.html', 
                             message='Leave request not found', 
                             success=False)
    
    # Mark token as used
    token.used = True
    
    if token.role == 'parent' and token.action == 'approve':
        leave.parent_status = 'approved'
        
        # Find HoD and send email
        student = User.query.get(leave.student_id)
        hod = User.query.filter_by(role='hod', department=student.department).first()
        
        if hod:
            # Generate new tokens for HoD
            new_token_value = secrets.token_urlsafe(32)
            new_reject_token_value = secrets.token_urlsafe(32)
            expiry = datetime.now() + timedelta(hours=48)
            
            new_token = Token(
                token=new_token_value,
                leave_id=leave.id,
                role='hod',
                action='approve',
                expiry=expiry,
                used=False
            )
            new_reject_token = Token(
                token=new_reject_token_value,
                leave_id=leave.id,
                role='hod',
                action='reject',
                expiry=expiry,
                used=False
            )
            db.session.add_all([new_token, new_reject_token])
            db.session.commit()
            
            try:
                send_approval_email(hod.email, student.name, leave, new_token_value, new_reject_token_value, 'hod')
            except Exception as e:
                logging.error(f"Failed to send email to HoD: {str(e)}")
        
        message = 'Leave request approved successfully! HoD has been notified for next approval.'
        
    elif token.role == 'hod' and token.action == 'approve':
        leave.hod_status = 'approved'
        message = 'Leave request approved successfully! Admin will review for final approval.'
        
    elif token.action == 'reject':
        if token.role == 'parent':
            leave.parent_status = 'rejected'
        elif token.role == 'hod':
            leave.hod_status = 'rejected'
        leave.status = 'rejected'
        message = 'Leave request has been rejected.'
    
    db.session.commit()
    
    return render_template('approval_result.html', 
                         message=message, 
                         success=True,
                         leave=leave)

@app.route('/reject')
def reject_via_token():
    token_value = request.args.get('token')
    if not token_value:
        return render_template('approval_result.html', 
                             message='Invalid or missing token', 
                             success=False)
    
    from models import Token, Leave
    token = Token.query.filter_by(token=token_value, used=False).first()
    
    if not token:
        return render_template('approval_result.html', 
                             message='Invalid or already used token', 
                             success=False)
    
    if datetime.now() > token.expiry:
        return render_template('approval_result.html', 
                             message='This rejection link has expired (48 hours)', 
                             success=False)
    
    leave = Leave.query.get(token.leave_id)
    if not leave:
        return render_template('approval_result.html', 
                             message='Leave request not found', 
                             success=False)
    
    # Mark token as used
    token.used = True
    
    # Update leave status based on who rejected
    if token.role == 'parent':
        leave.parent_status = 'rejected'
    elif token.role == 'hod':
        leave.hod_status = 'rejected'
    
    leave.status = 'rejected'
    db.session.commit()
    
    return render_template('approval_result.html', 
                         message='Leave request has been rejected successfully.', 
                         success=True,
                         leave=leave)

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

with app.app_context():
    # Import models and create tables
    import models
    db.create_all()
    
    # Initialize database with sample data if it's empty
    from init_db import initialize_database
    initialize_database()

if __name__ == '__main__':
    # Ensure upload directory exists
    os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
    app.run(host='0.0.0.0', port=5000, debug=True)
