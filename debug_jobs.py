from app import app, db
from models import Job

with app.app_context():
    jobs = Job.query.all()
    print(f"Total Jobs: {len(jobs)}")
    for job in jobs:
        print(f"- {job.title} ({job.location})")
