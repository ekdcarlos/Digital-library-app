from app import create_app, db, bcrypt
from app.models.user import User

app = create_app()

def create_admin():
    with app.app_context():
        # A safe, internal email address that won't clash with the real world
        admin_email = 'admin.digitallib@gmail.com'
        existing_admin = User.query.filter_by(email=admin_email).first()
        
        if existing_admin:
            print("Admin account already exists!")
            return

        hashed_pw = bcrypt.generate_password_hash('Outlander02').decode('utf-8')
        admin = User(
            student_id='ADMIN-ROOT',  # <--- CHANGED THIS to avoid the UNIQUE error
            username='Library Administrator',
            email=admin_email,
            password_hash=hashed_pw,
            role='admin'
        )
        
        db.session.add(admin)
        db.session.commit()
        print("✅ Admin account created successfully!")
        print("Email: admin.digitallib@gmail.com")
        print("Password: Outlander02")

if __name__ == '__main__':
    create_admin()