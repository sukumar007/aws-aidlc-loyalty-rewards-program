from datetime import datetime, timezone
from app.extensions import db


class Notification(db.Model):
    __tablename__ = 'notifications'

    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    type = db.Column(db.String(50), nullable=False)
    message = db.Column(db.Text, nullable=False)
    email_subject = db.Column(db.String(200), nullable=False)
    email_body = db.Column(db.Text, nullable=False)
    sms_body = db.Column(db.Text, nullable=True)
    sms_sent = db.Column(db.Boolean, nullable=False, default=False)
    sms_sent_at = db.Column(db.DateTime, nullable=True)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    def __repr__(self):
        return f'<Notification {self.type} user={self.user_id}>'
