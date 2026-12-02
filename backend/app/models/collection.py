from app import db
from datetime import datetime

class Collection(db.Model):
    __tablename__ = 'collections'

    collection_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    # FIXED: Using 'student_id' which matches your User model's primary key
    student_id = db.Column(db.String(50), db.ForeignKey('users.student_id'), nullable=False) 
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def to_dict(self):
        return {
            'collection_id': self.collection_id,
            'student_id': self.student_id,
            'name': self.name,
            'description': self.description,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }