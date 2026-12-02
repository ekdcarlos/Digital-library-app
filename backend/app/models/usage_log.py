from app import db
from datetime import datetime

class UsageLog(db.Model):
    __tablename__ = 'usage_logs'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    student_id = db.Column(db.String(50), db.ForeignKey('users.student_id'), nullable=True) # Nullable for anonymous searches
    resource_id = db.Column(db.Integer, db.ForeignKey('resources.resource_id'), nullable=True)
    action_type = db.Column(db.String(50), nullable=False) # 'search', 'view', 'save', 'download'
    query_text = db.Column(db.String(255), nullable=True) # Only for searches
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'student_id': self.student_id,
            'resource_id': self.resource_id,
            'action_type': self.action_type,
            'query_text': self.query_text,
            'timestamp': self.timestamp.isoformat() if self.timestamp else None
        }