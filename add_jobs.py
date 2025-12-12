from app import app, db
from models import User, Job
from datetime import datetime

jobs_data = [
    {
        "title": "Machine Learning Engineer",
        "description": "Develop and deploy ML models for our recommendation engine. Experience with TensorFlow or PyTorch required.",
        "location": "San Francisco, CA",
        "salary_range": "$140k - $180k",
        "skills_required": "Python, TensorFlow, PyTorch, SQL",
        "task_question": "What is the function to compute the mean in NumPy?",
        "task_answer": "mean"
    },
    {
        "title": "DevOps Engineer",
        "description": "Manage our CI/CD pipelines and cloud infrastructure. AWS and Docker experience is a must.",
        "location": "Remote",
        "salary_range": "$110k - $140k",
        "skills_required": "AWS, Docker, Kubernetes, Jenkins",
        "task_question": "Which command is used to list running containers in Docker?",
        "task_answer": "docker ps"
    },
    {
        "title": "Full Stack Developer",
        "description": "Build end-to-end web applications using MERN stack.",
        "location": "Austin, TX",
        "salary_range": "$100k - $130k",
        "skills_required": "MongoDB, Express, React, Node.js",
        "task_question": "What does DOM stand for?",
        "task_answer": "Document Object Model"
    },
    {
        "title": "Data Analyst",
        "description": "Analyze large datasets to extract actionable insights. Proficiency in SQL and Tableau.",
        "location": "New York, NY",
        "salary_range": "$90k - $110k",
        "skills_required": "SQL, Tableau, Excel, Python",
        "task_question": "Which SQL clause is used to filter records?",
        "task_answer": "WHERE"
    },
    {
        "title": "Product Manager",
        "description": "Lead the product vision and roadmap. Work closely with engineering and design teams.",
        "location": "Remote",
        "salary_range": "$130k - $160k",
        "skills_required": "Product Management, Agile, Jira",
        "task_question": "What is MVP short for in product development?",
        "task_answer": "Minimum Viable Product"
    },
        {
        "title": "UI/UX Designer",
        "description": "Design intuitive and beautiful user interfaces for our mobile and web apps.",
        "location": "Los Angeles, CA",
        "salary_range": "$95k - $125k",
        "skills_required": "Figma, Adobe XD, CSS",
        "task_question": "What is the primary tool for vector design?",
        "task_answer": "Adobe Illustrator"
    },
    {
        "title": "Cybersecurity Analyst",
        "description": "Monitor and secure our networks against threats. Experience with SIEM tools.",
        "location": "Washington, D.C.",
        "salary_range": "$115k - $145k",
        "skills_required": "Network Security, SIEM, Firewall, Linux",
        "task_question": "What does SQLi stand for?",
        "task_answer": "SQL Injection"
    },
    {
        "title": "Cloud Architect",
        "description": "Design scalable and secure cloud architecture.",
        "location": "Seattle, WA",
        "salary_range": "$150k - $190k",
        "skills_required": "AWS, Azure, Terraform",
        "task_question": "What service provides virtual servers in AWS?",
        "task_answer": "EC2"
    },
    {
        "title": "Mobile App Developer (iOS)",
        "description": "Build high-performance iOS applications using Swift.",
        "location": "Remote",
        "salary_range": "$110k - $140k",
        "skills_required": "Swift, iOS, Xcode",
        "task_question": "What is the primary language for iOS development?",
        "task_answer": "Swift"
    },
    {
        "title": "Technical Writer",
        "description": "Create clear and concise technical documentation for our APIs.",
        "location": "Remote",
        "salary_range": "$70k - $90k",
        "skills_required": "Technical Writing, API, Markdown",
        "task_question": "What file format is commonly used for documentation on GitHub?",
        "task_answer": "Markdown"
    }
]

with app.app_context():
    # Get the default employer
    employer = User.query.filter_by(email='employer@techcorp.com').first()
    
    if not employer:
        print("Error: Default employer not found. Please run seed_db.py first.")
    else:
        print(f"Adding {len(jobs_data)} new jobs...")
        for job_data in jobs_data:
            # Check if job title already exists to avoid duplicates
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
        print("Jobs added successfully!")
