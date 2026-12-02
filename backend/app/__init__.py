from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_mail import Mail
import os
from dotenv import load_dotenv

load_dotenv()

db = SQLAlchemy()
bcrypt = Bcrypt()
mail = Mail()

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-me')
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///digital_library.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # --- EMAIL CONFIGURATION ---
    app.config['MAIL_SERVER'] = 'smtp.gmail.com'
    app.config['MAIL_PORT'] = 587
    app.config['MAIL_USE_TLS'] = True
    app.config['MAIL_USERNAME'] = 'admin.digitallib@gmail.com'      
    app.config['MAIL_PASSWORD'] = 'wezj fslb scrv exck'  
    app.config['MAIL_DEFAULT_SENDER'] = 'admin.digitallib@gmail.com'
    
    db.init_app(app)
    bcrypt.init_app(app)
    mail.init_app(app)
    
    CORS(app, resources={r"/api/*": {"origins": "*"}}, supports_credentials=True, allow_headers=["Content-Type", "Authorization"])

    # Register blueprints
    from app.routes.auth import auth_bp
    app.register_blueprint(auth_bp, url_prefix='/api/auth')

    from app.routes.resources import resources_bp
    app.register_blueprint(resources_bp, url_prefix='/api/resources')

    from app.routes.collections import collections_bp
    app.register_blueprint(collections_bp, url_prefix='/api/collections')

    from app.routes.analytics import analytics_bp
    app.register_blueprint(analytics_bp, url_prefix='/api/analytics')

    with app.app_context():
        from app.models.user import User
        from app.models.resource import Resource
        from app.models.collection import Collection
        from app.models.collection_resource import CollectionResource
        from app.models.usage_log import UsageLog
        db.create_all()

    @app.route('/')
    def home():
        return {'message': 'Digital Library API is running', 'status': 'ok'}

    return app