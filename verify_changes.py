from app import app
from models import Job, User

def test_job_search():
    with app.app_context():
        # Test 1: Check total jobs
        total_jobs = Job.query.count()
        print(f"Total jobs in DB: {total_jobs}")
        if total_jobs < 10:
            print("FAIL: Job count is low.")
        else:
            print("PASS: Job count is sufficient.")

        # Test 2: Search by title
        search_term = "Python"
        jobs = Job.query.filter(
            (Job.title.like(f"%{search_term}%")) | 
            (Job.skills_required.like(f"%{search_term}%"))
        ).all()
        print(f"Jobs found for '{search_term}': {len(jobs)}")
        if len(jobs) > 0:
            print("PASS: Search returned results.")
        else:
            print("FAIL: Search returned no results.")

        # Test 3: Search by non-existent term
        search_term = "NonExistentJob123"
        jobs = Job.query.filter(Job.title.like(f"%{search_term}%")).all()
        if len(jobs) == 0:
            print("PASS: Negative search works.")
        else:
            print("FAIL: Negative search returned results.")

if __name__ == "__main__":
    test_job_search()
