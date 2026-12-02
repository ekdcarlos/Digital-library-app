from flask import Blueprint, request, jsonify
from app import db, bcrypt, mail, create_app
from app.models.user import User
from flask_mail import Message
import jwt
import datetime
import os
import threading

auth_bp = Blueprint('auth', __name__)

# ==========================================
# BACKGROUND EMAIL FUNCTION
# ==========================================
def send_emails_in_background(app, new_user):
    with app.app_context():
        # 1. Send Welcome Email to Student
        try:
            msg = Message(
                subject="Welcome to the Digital Library App!",
                recipients=[new_user.email],
                body=f"""Hello {new_user.username},

Your account has been successfully created on the Digital Library Access and Management App.

Here are your details:
Student ID: {new_user.student_id}
Email: {new_user.email}

You can now log in, search for resources, and save them to your collections.

Welcome aboard!
The Library Team"""
            )
            mail.send(msg)
            print(f"✅ Welcome email sent to student: {new_user.email}")
        except Exception as e:
            print(f"❌ Failed to send welcome email: {str(e)}")

        # 2. Send Notification to Admin
        admin_email = 'admin.digitallib@gmail.com' 
        try:
            admin_msg = Message(
                subject="🔔 New Student Registration Alert",
                recipients=[admin_email],
                body=f"""Hello Admin,

A new student has just registered on the Digital Library App.

Student Details:
----------------
Name: {new_user.username}
Email: {new_user.email}
Student ID: {new_user.student_id}
Date: {new_user.created_at.strftime('%Y-%m-%d %H:%M:%S')}

Please log in to the Admin Dashboard to view the updated analytics."""
            )
            mail.send(admin_msg)
            print(f"✅ Admin notification sent for student: {new_user.username}")
        except Exception as e:
            print(f"❌ Failed to send admin notification: {str(e)}")


# ---------- REGISTER ----------
@auth_bp.route('/register', methods=['POST'])
def register():
    try:
        data = request.get_json()

        # Validate required fields
        required = ['studentId', 'username', 'email', 'password']
        for field in required:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400

        # Check if email already exists
        if User.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already registered'}), 409

        # Check if student ID already exists
        if User.query.filter_by(student_id=data['studentId']).first():
            return jsonify({'error': 'Student ID already registered'}), 409

        # Hash the password
        hashed = bcrypt.generate_password_hash(data['password']).decode('utf-8')

        # Create new user
        new_user = User(
            student_id=data['studentId'],
            username=data['username'],
            email=data['email'],
            password_hash=hashed,
            role='student'
        )

        db.session.add(new_user)
        db.session.commit()

        # --- START EMAIL THREAD ---
        # We need to get the current Flask app instance to pass to the thread
        from flask import current_app
        app = current_app._get_current_object()
        
        # Start the email sending in the background!
        threading.Thread(target=send_emails_in_background, args=(app, new_user)).start()

        # Immediately return success to React
        return jsonify({
            'message': 'Account created successfully',
            'user': new_user.to_dict()
        }), 201

    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ---------- LOGIN ----------
@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        data = request.get_json()

        if not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Email and password are required'}), 400

        user = User.query.filter_by(email=data['email']).first()

        if not user:
            return jsonify({'error': 'Invalid email or password'}), 401

        if not bcrypt.check_password_hash(user.password_hash, data['password']):
            return jsonify({'error': 'Invalid email or password'}), 401

        token = jwt.encode({
            'student_id': user.student_id,
            'email': user.email,
            'role': user.role,
            'exp': datetime.datetime.utcnow() + datetime.timedelta(days=7)
        }, os.getenv('SECRET_KEY', 'dev-secret-key-change-me'), algorithm='HS256')

        return jsonify({
            'message': 'Login successful',
            'token': token,
            'user': user.to_dict()
        }), 200

    except Exception as e:
        return jsonify({'error': str(e)}), 500