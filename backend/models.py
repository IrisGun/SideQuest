from flask_sqlalchemy import SQLAlchemy
from datetime import datetime, date as dateobject

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    telegram_id = db.Column(db.String, unique=True)
    email = db.Column(db.String, unique=True)
    username = db.Column(db.String)
    xp = db.Column(db.Integer, default=0)
    level = db.Column(db.Integer, default=1)
    streak = db.Column(db.Integer, default=0)
    last_quest_date = db.Column(db.Date)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    completions = db.relationship('QuestCompletion', backref='user', lazy=True, cascade='all, delete-orphan')

class Quest(db.Model):
    __tablename__ = 'quests'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String, nullable=False)
    description = db.Column(db.String, nullable=False)
    difficulty = db.Column(db.String)  # easy, medium, hard
    xp = db.Column(db.Integer, default=0)
    category = db.Column(db.String)
    
    completions = db.relationship('QuestCompletion', backref='quest', lazy=True)

class QuestCompletion(db.Model):
    __tablename__ = 'quest_completions'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    quest_id = db.Column(db.Integer, db.ForeignKey('quests.id'), nullable=False)
    completed_date = db.Column(db.Date, default=dateobject.today)
    completed_at = db.Column(db.DateTime, default=datetime.utcnow)
    xp_earned = db.Column(db.Integer)
