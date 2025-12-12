from extensions import db, login_manager
from flask_login import UserMixin
from datetime import datetime

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    first_name = db.Column(db.String(50))
    last_name = db.Column(db.String(50))
    role = db.Column(db.String(20), nullable=False) # 'seeker' or 'employer'
    skills = db.Column(db.Text) # Comma separated skills
    bio = db.Column(db.Text, default='') # User bio
    profile_picture = db.Column(db.String(200), default='') # Default avatar
    phone = db.Column(db.String(20), default='')
    location = db.Column(db.String(100), default='')
    experience_level = db.Column(db.String(50), default='') # Entry, Mid, Senior
    
    # Relationships
    jobs_posted = db.relationship('Job', backref='employer', lazy=True)
    applications = db.relationship('Application', backref='applicant', lazy=True)
    saved_jobs = db.relationship('SavedJob', backref='user', lazy=True)

class Job(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    location = db.Column(db.String(100))
    salary_range = db.Column(db.String(100))
    skills_required = db.Column(db.Text)
    employer_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Additional fields
    job_type = db.Column(db.String(50), default='Full-Time') # Full-Time, Part-Time, Contract, Remote
    experience_level = db.Column(db.String(50), default='Mid') # Entry, Mid, Senior
    industry = db.Column(db.String(100), default='')
    
    # Micro-task
    task_question = db.Column(db.Text)
    task_answer = db.Column(db.String(200)) # Simple exact match for now

    applications = db.relationship('Application', backref='job', lazy=True)
    saved_by = db.relationship('SavedJob', backref='job', lazy=True)

class Application(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    job_id = db.Column(db.Integer, db.ForeignKey('job.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    status = db.Column(db.String(20), default='Applied') # Applied, Interview, Rejected, Hired
    resume_score = db.Column(db.Integer) # AI Score 0-100
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    interview_date = db.Column(db.DateTime, nullable=True)
    notes = db.Column(db.Text, default='')

class SavedJob(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
    job_id = db.Column(db.Integer, db.ForeignKey('job.id'), nullable=False)
    saved_at = db.Column(db.DateTime, default=datetime.utcnow)
