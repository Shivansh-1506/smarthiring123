from app import app, db
from models import User, Job
from werkzeug.security import generate_password_hash

with app.app_context():
    db.create_all()
    
    # Check if data exists
    if not User.query.filter_by(email='employer@techcorp.com').first():
        print("Seeding database...")
        
        # Create Employer
        employer = User(
            email='employer@techcorp.com',
            password_hash=generate_password_hash('password', method='pbkdf2:sha256'),
            first_name='Tech',
            last_name='Corp',
            role='employer',
            skills='Leadership,Management'
        )
        db.session.add(employer)
        db.session.commit()
        
        # Create Job
        job = Job(
            title='Senior Python Developer',
            description='We are looking for an expert in Flask and AI integration to join our elite team. You will be working on cutting-edge features like AI resume scoring and micro-task verification systems.',
            location='Remote',
            salary_range='$120k - $150k',
            skills_required='Python, Flask, AI, SQL',
            employer_id=employer.id,
            task_question='What is the result of 10 // 3 in Python?',
            task_answer='3'
        )
        db.session.add(job)
        
        # Create Job 2
        job2 = Job(
            title='Frontend Engineer',
            description='Join us to build beautiful glassmorphism UIs.',
            location='New York, NY',
            salary_range='$100k - $130k',
            skills_required='HTML, CSS, JavaScript, React',
            employer_id=employer.id,
            task_question='Which HTML tag is used for the largest heading?',
            task_answer='<h1>'
        )
        db.session.add(job2)
        
        db.session.commit()
        print("Database seeded successfully!")
    else:
        print("Database already contains data.")
