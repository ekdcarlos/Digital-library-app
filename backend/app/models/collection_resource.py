from app import db
from datetime import datetime

class CollectionResource(db.Model):
    __tablename__ = 'collection_resources'

    cr_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    collection_id = db.Column(db.Integer, db.ForeignKey('collections.collection_id'), nullable=False)
    resource_id = db.Column(db.Integer, db.ForeignKey('resources.resource_id'), nullable=False)
    added_at = db.Column(db.DateTime, default=datetime.utcnow)
    notes = db.Column(db.Text, nullable=True)

    # Relationship to easily get the resource details
    resource = db.relationship('Resource', backref='saved_in_collections')

    def to_dict(self):
        return {
            'cr_id': self.cr_id,
            'collection_id': self.collection_id,
            'resource_id': self.resource_id,
            'added_at': self.added_at.isoformat() if self.added_at else None,
            'notes': self.notes,
            'resource_details': self.resource.to_dict() if self.resource else None
        }