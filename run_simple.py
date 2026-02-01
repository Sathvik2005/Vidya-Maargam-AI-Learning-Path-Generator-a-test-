"""
AI Learning Path Generator - Universal Server
Works on any system without C++ Build Tools
Created by: Your Name
"""
import os
import sys
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

from pathlib import Path
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

from flask import Flask, render_template, jsonify, request, session, redirect, url_for, flash
from datetime import datetime
import json
import uuid

# Create a simple Flask app
app = Flask(__name__, 
            template_folder='web_app/templates',
            static_folder='web_app/static')

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['DEBUG'] = True

# Override Jinja's url_for globally to handle blueprint routes
from flask import url_for as flask_url_for

def custom_url_for(endpoint, **values):
    """Custom url_for that maps blueprint routes to simple routes"""
    try:
        # Map blueprint routes to simplified routes
        if endpoint.startswith('auth.'):
            endpoint = endpoint.replace('auth.', '')
        if endpoint.startswith('main.'):
            endpoint = endpoint.replace('main.', '')
        return flask_url_for(endpoint, **values)
    except:
        return '/'

# Add to Jinja environment
app.jinja_env.globals['url_for'] = custom_url_for

# Initialize SQLite database for local development
try:
    from flask_sqlalchemy import SQLAlchemy
    from flask_login import LoginManager, UserMixin, login_user, logout_user, current_user, login_required
    
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///learning_paths.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db = SQLAlchemy(app)
    login_manager = LoginManager(app)
    login_manager.login_view = 'login'
    
    class User(UserMixin, db.Model):
        id = db.Column(db.Integer, primary_key=True)
        username = db.Column(db.String(80), unique=True, nullable=False)
        email = db.Column(db.String(120), unique=True, nullable=False)
        
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
        
    with app.app_context():
        db.create_all()
    
    HAS_DB = True
except Exception as e:
    print(f"Database not available: {e}")
    HAS_DB = False
    
    # Fallback mock user
    class MockUser:
        is_authenticated = False
        is_active = False
        is_anonymous = True
        
    current_user = MockUser()
    
@app.context_processor
def inject_user():
    """Inject current_user into all templates"""
    return dict(
        current_user=current_user if HAS_DB else MockUser(),
        current_year=datetime.now().year
    )

@app.route('/')
def index():
    """Homepage"""
    return render_template('index.html',
                         expertise_levels={
                             'beginner': 'Just starting out',
                             'intermediate': 'Some experience',
                             'advanced': 'Proficient',
                             'expert': 'Master level'
                         },
                         time_commitments={
                             'minimal': '2-3 hours/week',
                             'moderate': '5-8 hours/week',
                             'substantial': '10-15 hours/week',
                             'intensive': '15+ hours/week'
                         },
                         categories=['Programming', 'Data Science', 'Cloud'],
                         skills_by_category={
                             'Programming': ['Python', 'JavaScript', 'Java'],
                             'Data Science': ['Machine Learning', 'Data Analysis'],
                             'Cloud': ['AWS', 'Azure', 'GCP']
                         },
                         all_skills=['Python', 'JavaScript', 'Machine Learning', 'AWS'])

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'ai-learning-path-generator',
        'timestamp': datetime.utcnow().isoformat(),
        'mode': 'simple-development'
    })

@app.route('/dashboard')
def dashboard():
    """Dashboard for authenticated users"""
    return render_template('dashboard.html' if Path('web_app/templates/dashboard.html').exists() 
                         else 'index.html')

@app.route('/generate', methods=['POST'])
def generate_path():
    """Generate a learning path (mock data for now)"""
    data = request.form
    
    # Create mock learning path
    path_id = str(uuid.uuid4())
    mock_path = {
        'id': path_id,
        'title': f'Complete {data.get("topic", "Programming")} Learning Path',
        'description': f'A comprehensive path to master {data.get("topic", "Programming")}',
        'topic': data.get('topic', 'Programming'),
        'expertise_level': data.get('expertise_level', 'beginner'),
        'learning_style': data.get('learning_style', 'visual'),
        'time_commitment': data.get('time_commitment', 'moderate'),
        'duration_weeks': int(data.get('duration_weeks', 8)),
        'created_at': datetime.now().isoformat(),
        'milestones': [
            {
                'title': 'Fundamentals',
                'description': 'Learn the core concepts and basics',
                'estimated_hours': 10,
                'resources': [
                    {'type': 'video', 'url': f'https://www.youtube.com/results?search_query={data.get("topic", "programming")}+tutorial', 'description': 'Video tutorials'},
                    {'type': 'article', 'url': f'https://www.google.com/search?q={data.get("topic", "programming")}+guide', 'description': 'Online guides'}
                ],
                'skills_gained': ['Basic concepts', 'Fundamentals', 'Core principles']
            },
            {
                'title': 'Intermediate Concepts',
                'description': 'Build on the fundamentals',
                'estimated_hours': 15,
                'resources': [
                    {'type': 'course', 'url': f'https://www.coursera.org/search?query={data.get("topic", "programming")}', 'description': 'Online courses'},
                    {'type': 'book', 'url': f'https://www.amazon.com/s?k={data.get("topic", "programming")}+book', 'description': 'Recommended books'}
                ],
                'skills_gained': ['Advanced techniques', 'Best practices', 'Real-world application']
            },
            {
                'title': 'Advanced Mastery',
                'description': 'Become an expert',
                'estimated_hours': 20,
                'resources': [
                    {'type': 'project', 'url': f'https://github.com/search?q={data.get("topic", "programming")}+projects', 'description': 'Practice projects'},
                    {'type': 'documentation', 'url': f'https://www.google.com/search?q={data.get("topic", "programming")}+documentation', 'description': 'Official documentation'}
                ],
                'skills_gained': ['Expert-level skills', 'Production-ready', 'Industry standards']
            }
        ],
        'total_hours': 45,
        'prerequisites': ['Basic computer skills', 'Internet access'],
        'goals': data.getlist('goals') if hasattr(data, 'getlist') else ['Master the topic', 'Build projects']
    }
    
    # Store in session
    session['current_path'] = mock_path
    session['path_id'] = path_id
    
    return jsonify({'success': True, 'redirect_url': url_for('result'), 'path_id': path_id})

@app.route('/result')
def result():
    """Show generated learning path"""
    path_data = session.get('current_path')
    if not path_data:
        flash('No learning path found. Please generate a new one.', 'warning')
        return redirect(url_for('index'))
    
    return render_template('result.html' if Path('web_app/templates/result.html').exists() else 'index.html',
                         path=path_data)

# Auth routes (placeholders)
@app.route('/login')
def login():
    """Login page (mock)"""
    return redirect(url_for('index'))

@app.route('/register')
def register():
    """Register page (mock)"""
    return redirect(url_for('index'))

@app.route('/logout')
def logout():
    """Logout (clear session)"""
    session.clear()
    return redirect(url_for('index'))

if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    print(f"""
    ╔════════════════════════════════════════════════════════════╗
    ║  AI Learning Path Generator - Universal Edition           ║
    ╠════════════════════════════════════════════════════════════╣
    ║  🌐 Server: http://localhost:{port}                        ║
    ║  ✅ Works everywhere - No build tools required            ║
    ║  💾 Database: {'SQLite' if HAS_DB else 'Session-based'}                              ║
    ║  🎨 Theme: Professional Red & White                       ║
    ╚════════════════════════════════════════════════════════════╝
    
    📝 Features:
       - Learning path generation with mock data
       - Professional UI with glassmorphic design
       - Session-based storage
       - Health monitoring
    
    🚀 Ready to use! Open http://localhost:{port} in your browser
    """)
    
    app.run(host='0.0.0.0', port=port, debug=True, use_reloader=True)
