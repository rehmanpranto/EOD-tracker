from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class EODReport(db.Model):
    __tablename__ = 'eod_reports'
    
    id = db.Column(db.Integer, primary_key=True)
    agent_name = db.Column(db.String(100), nullable=False)
    session_date = db.Column(db.Date, default=lambda: datetime.utcnow().date())
    session_hours = db.Column(db.Float)
    
    # New Leads Stats
    new_dials = db.Column(db.Integer, default=0)
    new_connected = db.Column(db.Integer, default=0)
    new_conversation = db.Column(db.Integer, default=0)
    new_pitched = db.Column(db.Integer, default=0)
    new_interested = db.Column(db.Integer, default=0)
    new_booked = db.Column(db.Integer, default=0)
    
    # Redial Stats
    redial_dials = db.Column(db.Integer, default=0)
    redial_connected = db.Column(db.Integer, default=0)
    redial_conversation = db.Column(db.Integer, default=0)
    redial_pitched = db.Column(db.Integer, default=0)
    redial_interested = db.Column(db.Integer, default=0)
    redial_booked = db.Column(db.Integer, default=0)
    
    # Follow Up Stats
    followup_attempted = db.Column(db.Integer, default=0)
    followup_reached = db.Column(db.Integer, default=0)
    followup_moved = db.Column(db.Integer, default=0)
    followup_still = db.Column(db.Integer, default=0)
    followup_dead = db.Column(db.Integer, default=0)
    
    # Interested Stats
    interested_attempted = db.Column(db.Integer, default=0)
    interested_reached = db.Column(db.Integer, default=0)
    interested_still = db.Column(db.Integer, default=0)
    interested_booked = db.Column(db.Integer, default=0)
    interested_dropped = db.Column(db.Integer, default=0)
    
    # EOD Check-in Questions
    q1 = db.Column(db.Text)
    q2 = db.Column(db.Text)
    q3 = db.Column(db.Text)
    q4 = db.Column(db.Text)
    q5 = db.Column(db.Text)
    q6 = db.Column(db.Text)
    
    # Rating
    rating = db.Column(db.Integer)
    rating_reason = db.Column(db.Text)
    
    # Metadata
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    def to_dict(self):
        return {
            'id': self.id,
            'agent_name': self.agent_name,
            'session_date': self.session_date.isoformat() if self.session_date else None,
            'session_hours': self.session_hours,
            'new': {
                'dials': self.new_dials,
                'connected': self.new_connected,
                'conversation': self.new_conversation,
                'pitched': self.new_pitched,
                'interested': self.new_interested,
                'booked': self.new_booked
            },
            'redial': {
                'dials': self.redial_dials,
                'connected': self.redial_connected,
                'conversation': self.redial_conversation,
                'pitched': self.redial_pitched,
                'interested': self.redial_interested,
                'booked': self.redial_booked
            },
            'followup': {
                'attempted': self.followup_attempted,
                'reached': self.followup_reached,
                'moved': self.followup_moved,
                'still': self.followup_still,
                'dead': self.followup_dead
            },
            'interested': {
                'attempted': self.interested_attempted,
                'reached': self.interested_reached,
                'still': self.interested_still,
                'booked': self.interested_booked,
                'dropped': self.interested_dropped
            },
            'q1': self.q1,
            'q2': self.q2,
            'q3': self.q3,
            'q4': self.q4,
            'q5': self.q5,
            'q6': self.q6,
            'rating': self.rating,
            'rating_reason': self.rating_reason,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
