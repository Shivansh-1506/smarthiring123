from app import app, db
from models import User, Job

more_jobs_data = [
    {
        "title": "Digital Marketing Specialist",
        "description": "Lead our digital marketing campaigns and SEO strategies.",
        "location": "Remote",
        "salary_range": "$70k - $90k",
        "skills_required": "SEO, Google Analytics, Content Marketing",
        "task_question": "What does SEO stand for?",
        "task_answer": "Search Engine Optimization"
    },
    {
        "title": "Human Resources Manager",
        "description": "Oversee recruitment, employee relations, and company culture.",
        "location": "Chicago, IL",
        "salary_range": "$85k - $110k",
        "skills_required": "HR Management, Communication, Conflict Resolution",
        "task_question": "What is the standard document for employee rights?",
        "task_answer": "Employee Handbook"
    },
    {
        "title": "Sales Representative",
        "description": "Drive sales and build relationships with potential clients.",
        "location": "Boston, MA",
        "salary_range": "$60k - $80k + Commission",
        "skills_required": "Sales, CRM, Negotiation",
        "task_question": "What is the first step in the sales process?",
        "task_answer": "Prospecting"
    },
    {
        "title": "Graphic Designer",
        "description": "Create visual concepts for our branding and marketing materials.",
        "location": "Remote",
        "salary_range": "$65k - $90k",
        "skills_required": "Photoshop, Illustrator, InDesign",
        "task_question": "What color mode is used for print design?",
        "task_answer": "CMYK"
    },
    {
        "title": "Customer Support Specialist",
        "description": "Assist customers with inquiries and technical issues.",
        "location": "Remote",
        "salary_range": "$50k - $70k",
        "skills_required": "Communication, Problem Solving, Zendesk",
        "task_question": "What is the most important skill in customer service?",
        "task_answer": "Empathy"
    }
]

with app.app_context():
    employer = User.query.filter_by(email='employer@techcorp.com').first()
    if employer:
        print(f"Adding {len(more_jobs_data)} more jobs...")
        for job_data in more_jobs_data:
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
                print(f"Skipped (Already exists): {job_data['title']}")
        db.session.commit()
        print("Additional jobs added successfully!")
    else:
        print("Employer not found!")
