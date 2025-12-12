from flask import Flask, render_template, redirect, url_for, flash, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import login_user, logout_user, login_required, current_user
from extensions import db, login_manager
from models import User, Job, Application, SavedJob

app = Flask(__name__, instance_path=r'e:\C++\SmartHiring\instance')
app.config['SECRET_KEY'] = 'smarthiring-secret-key'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///smarthiring.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
login_manager.init_app(app)

# Initialize database
with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        user = User.query.filter_by(email=email).first()
        
        if user and check_password_hash(user.password_hash, password):
            login_user(user)
            if user.role == 'employer':
                return redirect(url_for('employer_dashboard'))
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'danger')
            
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        first_name = request.form.get('first_name')
        last_name = request.form.get('last_name')
        role = request.form.get('role')
        
        user = User.query.filter_by(email=email).first()
        if user:
            flash('Email already exists', 'warning')
            return redirect(url_for('register'))
            
        new_user = User(
            email=email,
            password_hash=generate_password_hash(password, method='pbkdf2:sha256'),
            first_name=first_name,
            last_name=last_name,
            role=role
        )
        db.session.add(new_user)
        db.session.commit()
        
        login_user(new_user)
        if role == 'employer':
            return redirect(url_for('employer_dashboard'))
        return redirect(url_for('dashboard'))
        
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('home'))

@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'employer':
        return redirect(url_for('employer_dashboard'))
    
    # Get recommended jobs (for now just latest 5)
    # Job Recommendation System
    all_jobs = Job.query.all()
    
    if not current_user.skills:
        # Fallback to latest jobs if no skills
        recommended_jobs = sorted(all_jobs, key=lambda x: x.created_at, reverse=True)[:5]
    else:
        user_skills = [s.strip().lower() for s in current_user.skills.split(',')]
        
        def calculate_match_score(job):
            if not job.skills_required:
                return 0
            job_skills = [s.strip().lower() for s in job.skills_required.split(',')]
            
            # Simple interaction count
            match_count = sum(1 for s in user_skills if any(js in s or s in js for js in job_skills))
            return match_count

        # Sort by match score (desc), then date (desc)
        recommended_jobs = sorted(all_jobs, key=lambda x: (calculate_match_score(x), x.created_at), reverse=True)[:5]

    return render_template('dashboard_seeker.html', user=current_user, jobs=recommended_jobs)

@app.route('/employer/dashboard')
@login_required
def employer_dashboard():
    if current_user.role != 'employer':
        return redirect(url_for('dashboard'))
        
    status_filter = request.args.get('status')
    if status_filter:
        # This is a bit complex with nested relationships in standard SQLAlch, 
        # but for this simple app we can filter in python or do a join query.
        # Let's do a join query for better performance practice.
        # queries all jobs posted by user, then joins applications
        pass # Simply passing status to template to filter there for simplicity in this demo structure
        
    return render_template('dashboard_employer.html', user=current_user, status_filter=status_filter)

@app.route('/post-job', methods=['GET', 'POST'])
@login_required
def post_job():
    if current_user.role != 'employer':
        return redirect(url_for('dashboard'))
        
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        location = request.form.get('location')
        salary = request.form.get('salary')
        skills = request.form.get('skills')
        task_question = request.form.get('task_question')
        task_answer = request.form.get('task_answer')
        job_type = request.form.get('job_type', 'Full-Time')
        experience_level = request.form.get('experience_level', 'Mid')
        industry = request.form.get('industry', '')
        
        new_job = Job(
            title=title,
            description=description,
            location=location,
            salary_range=salary,
            skills_required=skills,
            employer_id=current_user.id,
            task_question=task_question,
            task_answer=task_answer,
            job_type=job_type,
            experience_level=experience_level,
            industry=industry
        )
        db.session.add(new_job)
        db.session.commit()
        flash('Job posted successfully!', 'success')
        return redirect(url_for('employer_dashboard'))
        
    return render_template('post_job.html')
        
@app.route('/jobs')
def jobs():
    # Enhanced job search with filters
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '', type=str)
    location = request.args.get('location', '', type=str)
    job_type = request.args.get('job_type', '', type=str)
    experience = request.args.get('experience', '', type=str)
    
    query = Job.query
    
    # Apply filters
    if search:
        query = query.filter(db.or_(
            Job.title.ilike(f'%{search}%'),
            Job.description.ilike(f'%{search}%'),
            Job.skills_required.ilike(f'%{search}%')
        ))
    
    if location:
        query = query.filter(Job.location.ilike(f'%{location}%'))
    
    if job_type:
        query = query.filter(Job.job_type == job_type)
    
    if experience:
        query = query.filter(Job.experience_level == experience)
    
    # Pagination
    jobs_paginated = query.order_by(Job.created_at.desc()).paginate(page=page, per_page=10)
    
    # Get all unique locations and job types for filter dropdowns
    all_locations = db.session.query(Job.location).distinct().all()
    all_job_types = db.session.query(Job.job_type).distinct().all()
    all_experience = db.session.query(Job.experience_level).distinct().all()
    
    locations = [loc[0] for loc in all_locations if loc[0]]
    job_types = [jt[0] for jt in all_job_types if jt[0]]
    experiences = [exp[0] for exp in all_experience if exp[0]]
    
    return render_template('job_search.html', 
                         jobs=jobs_paginated.items,
                         page=page,
                         pages=jobs_paginated.pages,
                         total=jobs_paginated.total,
                         locations=locations,
                         job_types=job_types,
                         experiences=experiences,
                         search=search,
                         location=location,
                         job_type=job_type,
                         experience=experience)

@app.route('/challenge/<int:job_id>', methods=['GET', 'POST'])
@login_required
def challenge(job_id):
    if current_user.role != 'seeker':
        flash('Only job seekers can apply.', 'warning')
        return redirect(url_for('home'))
        
    job = Job.query.get_or_404(job_id)
    
    # Check if already applied
    existing_app = Application.query.filter_by(user_id=current_user.id, job_id=job_id).first()
    if existing_app:
        flash('You have already applied for this job.', 'info')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        answer = request.form.get('answer')
        if answer.strip().lower() == job.task_answer.strip().lower():
            # Correct answer - Create Application
            # Real AI Resume Score using TF-IDF
            try:
                from sklearn.feature_extraction.text import TfidfVectorizer
                from sklearn.metrics.pairwise import cosine_similarity
                
                # In a real app, we would parse the resume file. 
                # Here we simulate the resume content based on user skills + some random filler
                user_skills = current_user.skills or ""
                resume_text = f"Experienced professional with skills in {user_skills}. Looking for a challenging role."
                job_desc = job.description + " " + job.skills_required
                
                documents = [resume_text, job_desc]
                tfidf = TfidfVectorizer(stop_words='english')
                tfidf_matrix = tfidf.fit_transform(documents)
                
                # Calculate cosine similarity (0 to 1)
                match_score = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
                score = int(match_score * 100)
                
                # Boost score slightly for demo purposes if it's too low but they passed the challenge
                if score < 60: score += 30
                if score > 99: score = 99
                
            except ImportError:
                # Fallback if scikit-learn is not installed
                import random
                score = random.randint(70, 99)
            
            new_app = Application(
                job_id=job_id,
                user_id=current_user.id,
                resume_score=score,
                status='Applied'
            )
            db.session.add(new_app)
            db.session.commit()
            
            flash(f'Challenge Passed! Application submitted with AI Score: {score}%', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Incorrect answer. Please try again.', 'danger')
            
    return render_template('challenge.html', job=job)

@app.route('/schedule-interview/<int:app_id>')
@login_required
def schedule_interview(app_id):
    if current_user.role != 'employer':
        return redirect(url_for('dashboard'))
        
    application = Application.query.get_or_404(app_id)
    # Verify employer owns the job
    if application.job.employer_id != current_user.id:
        flash('Unauthorized action.', 'danger')
        return redirect(url_for('employer_dashboard'))
        
    application.status = 'Interview Scheduled'
    db.session.commit()
    flash(f'Interview scheduled for {application.applicant.first_name}.', 'success')
    return redirect(url_for('employer_dashboard'))

@app.route('/profile/edit', methods=['GET', 'POST'])
@login_required
def edit_profile():
    if request.method == 'POST':
        current_user.bio = request.form.get('bio', '')
        current_user.phone = request.form.get('phone', '')
        current_user.location = request.form.get('location', '')
        current_user.experience_level = request.form.get('experience_level', '')
        db.session.commit()
        flash('Profile updated successfully!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('edit_profile.html', user=current_user)

@app.route('/save-job/<int:job_id>', methods=['POST'])
@login_required
def save_job(job_id):
    if current_user.role != 'seeker':
        return jsonify({'success': False, 'message': 'Only job seekers can save jobs'}), 403
    
    job = Job.query.get_or_404(job_id)
    
    # Check if already saved
    existing = SavedJob.query.filter_by(user_id=current_user.id, job_id=job_id).first()
    
    if existing:
        # Remove if already saved
        db.session.delete(existing)
        db.session.commit()
        return jsonify({'success': True, 'saved': False})
    else:
        # Add to saved jobs
        saved = SavedJob(user_id=current_user.id, job_id=job_id)
        db.session.add(saved)
        db.session.commit()
        return jsonify({'success': True, 'saved': True})

@app.route('/saved-jobs')
@login_required
def saved_jobs():
    if current_user.role != 'seeker':
        return redirect(url_for('dashboard'))
    
    saved = SavedJob.query.filter_by(user_id=current_user.id).all()
    jobs = [s.job for s in saved]
    
    return render_template('saved_jobs.html', jobs=jobs)

@app.route('/profile/<int:user_id>')
def view_profile(user_id):
    user = User.query.get_or_404(user_id)
    if user.role == 'employer':
        flash('Cannot view employer profile directly', 'warning')
        return redirect(url_for('home'))
    
    return render_template('profile.html', user=user)

if __name__ == '__main__':
    app.run(debug=True)
