from app import app, db
from models import User, Job

new_jobs_data = [
    {
        "title": "Machine Learning Engineer",
        "description": "Design and implement machine learning models for our core product.",
        "location": "San Francisco, CA",
        "salary_range": "$130k - $160k",
        "skills_required": "Python, TensorFlow, PyTorch, Scikit-learn",
        "task_question": "What is overfitting?",
        "task_answer": "Modeling noise"
    },
    {
        "title": "Product Manager",
        "description": "Define product vision and strategy. Work closely with engineering and design.",
        "location": "New York, NY",
        "salary_range": "$110k - $140k",
        "skills_required": "Product Management, Agile, User Research",
        "task_question": "What does MVP stand for?",
        "task_answer": "Minimum Viable Product"
    },
    {
        "title": "DevOps Engineer",
        "description": "Manage infrastructure and deployment pipelines.",
        "location": "Remote",
        "salary_range": "$100k - $130k",
        "skills_required": "AWS, Docker, Kubernetes, Jenkins",
        "task_question": "What is the command to list docker containers?",
        "task_answer": "docker ps"
    },
    {
        "title": "UX Researcher",
        "description": "Conduct user research to inform design decisions.",
        "location": "Austin, TX",
        "salary_range": "$90k - $120k",
        "skills_required": "User Testing, Interviewing, Data Analysis",
        "task_question": "What is a persona?",
        "task_answer": "User archetype"
    },
    {
        "title": "Blockchain Developer",
        "description": "Build decentralized applications on Ethereum.",
        "location": "Remote",
        "salary_range": "$120k - $180k",
        "skills_required": "Solidity, Smart Contracts, Web3.js",
        "task_question": "What is the currency of Ethereum?",
        "task_answer": "Ether"
    }
]

with app.app_context():
    employer = User.query.filter_by(email='employer@techcorp.com').first()
    if employer:
        print(f"Adding {len(new_jobs_data)} new jobs...")
        for job_data in new_jobs_data:
            if not Job.query.filter_by(title=job_data['title']).first():
                new_job = Job(
                    title=job_data['title'],
                    description=job_data['description'],
                    location=job_data['location'],
                    salary_range=job_data['salary_range'],
                    skills_required=job_data['skills_required'],
                    employer_id=employer.id,
                    task_question=job_data['task_question'],
                    task_answer=job_data['task_answer']
                )
                db.session.add(new_job)
                print(f"Added: {job_data['title']}")
            else:
                print(f"Skipped: {job_data['title']}")
        db.session.commit()
        print("New jobs added successfully!")
    else:
        print("Employer not found! Run seed_db.py first.")
