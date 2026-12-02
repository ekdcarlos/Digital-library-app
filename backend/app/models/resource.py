from app import db
from datetime import datetime

class Resource(db.Model):
    """
    Represents a digital resource (e-book, e-journal, etc.) in the library.
    This matches the 'Resources' table in your proposal.
    """
    __tablename__ = 'resources'

    resource_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    title = db.Column(db.String(500), nullable=False)
    authors = db.Column(db.Text, nullable=True)  # Using Text for a list of authors
    journal = db.Column(db.String(255), nullable=True)
    year = db.Column(db.Integer, nullable=True)
    doi = db.Column(db.String(100), nullable=True)
    abstract = db.Column(db.Text, nullable=True)
    is_open_access = db.Column(db.Boolean, default=False)
    access_url = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        """Serialize the resource object to a dictionary for JSON responses."""
        return {
            'id': self.resource_id,
            'title': self.title,
            'authors': self.authors,
            'journal': self.journal,
            'year': self.year,
            'doi': self.doi,
            'abstract': self.abstract,
            'is_open_access': self.is_open_access,
            'access_url': self.access_url
        }

    def __repr__(self):
        return f'<Resource {self.title}>'