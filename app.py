"""
AI Learning Path Generator - Enhanced Backend with Real-Time Features
Created by: Your Name
Version: 2.1.0 - Professional Red & White Theme with WebSocket Support
"""
import os
import sys
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

from flask import Flask, render_template, jsonify, request, session, redirect, url_for, flash
from flask_socketio import SocketIO, emit
from flask_cors import CORS
from datetime import datetime
import json
import uuid
import time

# Create Flask app
app = Flask(__name__, 
            template_folder='web_app/templates',
            static_folder='web_app/static')

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['DEBUG'] = True

# Initialize SocketIO for real-time features
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Enable CORS
CORS(app, resources={r"/*": {"origins": "*"}})

# Database setup
try:
    from flask_sqlalchemy import SQLAlchemy
    from flask_login import LoginManager, UserMixin, login_user, logout_user, current_user, login_required
    from werkzeug.security import generate_password_hash, check_password_hash
    
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL', 'sqlite:///learning_paths.db')
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db = SQLAlchemy(app)
    login_manager = LoginManager(app)
    login_manager.login_view = 'login'
    
    # Models
    class User(UserMixin, db.Model):
        id = db.Column(db.Integer, primary_key=True)
        username = db.Column(db.String(80), unique=True, nullable=False)
        email = db.Column(db.String(120), unique=True, nullable=False)
        password_hash = db.Column(db.String(256))
        created_at = db.Column(db.DateTime, default=datetime.utcnow)
        paths = db.relationship('LearningPath', backref='user', lazy=True)
        
        def set_password(self, password):
            self.password_hash = generate_password_hash(password)
            
        def check_password(self, password):
            return check_password_hash(self.password_hash, password)
    
    class LearningPath(db.Model):
        id = db.Column(db.String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
        user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)
        topic = db.Column(db.String(200), nullable=False)
        expertise_level = db.Column(db.String(50))
        duration_weeks = db.Column(db.Integer)
        time_commitment = db.Column(db.String(50))
        path_data = db.Column(db.Text)  # JSON string
        created_at = db.Column(db.DateTime, default=datetime.utcnow)
        is_public = db.Column(db.Boolean, default=False)
        views = db.Column(db.Integer, default=0)
        
        def to_dict(self):
            return {
                'id': self.id,
                'topic': self.topic,
                'expertise_level': self.expertise_level,
                'duration_weeks': self.duration_weeks,
                'time_commitment': self.time_commitment,
                'path_data': json.loads(self.path_data) if self.path_data else None,
                'created_at': self.created_at.isoformat() if self.created_at else None,
                'views': self.views
            }
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
        
    with app.app_context():
        db.create_all()
    
    HAS_DB = True
    print("✅ Database initialized successfully")
    
except Exception as e:
    print(f"⚠️  Database not available: {e}")
    print("Running in fallback mode with session storage")
    HAS_DB = False
    db = None
    
    class MockUser:
        is_authenticated = False
        is_active = False
        is_anonymous = True
        id = None
        username = "Guest"
    
    current_user = MockUser()

# Context processor
@app.context_processor
def inject_user():
    """Inject current_user into all templates"""
    return dict(
        current_user=current_user if HAS_DB else MockUser(),
        current_year=datetime.now().year
    )

# ==============================================================================
# ROUTES
# ==============================================================================

@app.route('/')
def index():
    """Homepage with enhanced UI"""
    # Get recent public paths if database available
    recent_paths = []
    if HAS_DB:
        try:
            recent_paths = LearningPath.query.filter_by(is_public=True)\
                .order_by(LearningPath.created_at.desc())\
                .limit(6).all()
            recent_paths = [p.to_dict() for p in recent_paths]
        except:
            pass
    
    # Skills data for form
    skills_by_category = {
        'Programming': ['Python', 'JavaScript', 'Java', 'C++', 'TypeScript', 'Go', 'Rust'],
        'Data Science': ['Machine Learning', 'Data Analysis', 'Statistics', 'Deep Learning', 'NLP'],
        'Cloud': ['AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes'],
        'AI/ML': ['TensorFlow', 'PyTorch', 'Scikit-learn', 'Computer Vision', 'LLMs'],
        'DevOps': ['CI/CD', 'Jenkins', 'GitLab', 'Terraform', 'Ansible'],
        'Web Development': ['React', 'Vue.js', 'Angular', 'Node.js', 'Django', 'FastAPI']
    }
    
    all_skills = [skill for skills in skills_by_category.values() for skill in skills]
    
    return render_template('index.html',
                         expertise_levels={
                             'beginner': 'Just starting out - No prior knowledge needed',
                             'intermediate': 'Some experience - Basic understanding',
                             'advanced': 'Proficient - Strong foundation',
                             'expert': 'Master level - Deep expertise'
                         },
                         time_commitments={
                             'minimal': '2-3 hours/week - Casual learning',
                             'moderate': '5-8 hours/week - Steady progress',
                             'substantial': '10-15 hours/week - Focused study',
                             'intensive': '15+ hours/week - Accelerated learning'
                         },
                         categories=list(skills_by_category.keys()),
                         skills_by_category=skills_by_category,
                         all_skills=all_skills,
                         recent_paths=recent_paths)

@app.route('/health')
def health():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'ai-learning-path-generator',
        'version': '2.1.0',
        'database': 'connected' if HAS_DB else 'fallback',
        'websocket': 'enabled',
        'timestamp': datetime.utcnow().isoformat()
    })

@app.route('/dashboard')
def dashboard():
    """User dashboard showing saved paths"""
    if HAS_DB and current_user.is_authenticated:
        user_paths = LearningPath.query.filter_by(user_id=current_user.id)\
            .order_by(LearningPath.created_at.desc()).all()
        return render_template('dashboard.html', paths=[p.to_dict() for p in user_paths])
    else:
        # Show session-based paths for guest users
        session_paths = session.get('learning_paths', [])
        return render_template('dashboard.html', paths=session_paths)

@app.route('/generate', methods=['POST'])
def generate_path():
    """Generate learning path with real-time progress updates via WebSocket"""
    try:
        data = request.get_json()
        
        # Validate input
        required_fields = ['topic', 'expertise_level', 'duration_weeks', 'time_commitment']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing required field: {field}"}), 400
        
        # Generate unique path ID
        path_id = str(uuid.uuid4())
        
        # Emit start event
        socketio.emit('generation_started', {
            'path_id': path_id,
            'topic': data['topic'],
            'message': 'Starting learning path generation...'
        }, namespace='/')
        
        # Generate path in background thread
        socketio.start_background_task(generate_learning_path_async, path_id, data)
        
        return jsonify({
            "status": "processing",
            "path_id": path_id,
            "message": "Learning path generation started. Listen for real-time updates."
        }), 202
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def generate_learning_path_async(path_id, data):
    """Background task to generate learning path with progress updates"""
    try:
        # Step 1: Analyzing topic
        socketio.emit('generation_progress', {
            'path_id': path_id,
            'step': 1,
            'total_steps': 5,
            'message': f'Analyzing "{data["topic"]}"...',
            'progress': 20
        }, namespace='/')
        time.sleep(0.5)
        
        # Step 2: Research phase
        socketio.emit('generation_progress', {
            'path_id': path_id,
            'step': 2,
            'total_steps': 5,
            'message': 'Researching best resources and curriculum...',
            'progress': 40
        }, namespace='/')
        time.sleep(0.5)
        
        # Step 3: Building curriculum
        socketio.emit('generation_progress', {
            'path_id': path_id,
            'step': 3,
            'total_steps': 5,
            'message': 'Building personalized curriculum...',
            'progress': 60
        }, namespace='/')
        
        # Generate actual path
        path_data = generate_mock_path(data)
        
        # Step 4: Adding resources
        socketio.emit('generation_progress', {
            'path_id': path_id,
            'step': 4,
            'total_steps': 5,
            'message': 'Adding curated resources and projects...',
            'progress': 80
        }, namespace='/')
        time.sleep(0.5)
        
        # Step 5: Finalizing
        socketio.emit('generation_progress', {
            'path_id': path_id,
            'step': 5,
            'total_steps': 5,
            'message': 'Finalizing your personalized learning path...',
            'progress': 95
        }, namespace='/')
        time.sleep(0.3)
        
        # Save to database or session
        if HAS_DB and current_user.is_authenticated:
            try:
                learning_path = LearningPath(
                    id=path_id,
                    user_id=current_user.id,
                    topic=data['topic'],
                    expertise_level=data['expertise_level'],
                    duration_weeks=data['duration_weeks'],
                    time_commitment=data['time_commitment'],
                    path_data=json.dumps(path_data),
                    is_public=data.get('make_public', False)
                )
                db.session.add(learning_path)
                db.session.commit()
            except Exception as e:
                print(f"Database save error: {e}")
        else:
            # Save to session for guest users
            if 'learning_paths' not in session:
                session['learning_paths'] = []
            session['learning_paths'].append({
                'id': path_id,
                'topic': data['topic'],
                'expertise_level': data['expertise_level'],
                'duration_weeks': data['duration_weeks'],
                'time_commitment': data['time_commitment'],
                'path_data': path_data,
                'created_at': datetime.now().isoformat(),
                'views': 0
            })
            session.modified = True
        
        # Complete!
        socketio.emit('generation_complete', {
            'path_id': path_id,
            'message': 'Learning path generated successfully!',
            'progress': 100,
            'redirect_url': f'/result/{path_id}'
        }, namespace='/')
        
    except Exception as e:
        socketio.emit('generation_error', {
            'path_id': path_id,
            'error': str(e),
            'message': 'Failed to generate learning path. Please try again.'
        }, namespace='/')

def generate_mock_path(data):
    """Generate realistic mock learning path"""
    topic = data['topic']
    duration = data['duration_weeks']
    level = data['expertise_level']
    
    milestones = []
    weeks_per_milestone = max(2, duration // 3)
    
    # Milestone 1: Foundations
    milestones.append({
        "title": f"Foundation: Core {topic} Concepts",
        "duration_weeks": weeks_per_milestone,
        "description": f"Build a strong foundation in {topic} fundamentals, covering essential concepts and terminology.",
        "skills": [
            f"Understanding {topic} basics",
            "Core terminology and concepts",
            "Essential tools and setup",
            "Best practices and patterns"
        ],
        "resources": [
            {
                "title": f"Complete {topic} Fundamentals Course",
                "url": "https://www.coursera.org/learn/fundamentals",
                "type": "video",
                "duration": "15 hours",
                "priority": "high"
            },
            {
                "title": f"{topic} Documentation - Getting Started",
                "url": "https://docs.example.com/getting-started",
                "type": "documentation",
                "duration": "5 hours",
                "priority": "high"
            },
            {
                "title": f"Interactive {topic} Tutorial",
                "url": "https://www.freecodecamp.org/learn",
                "type": "interactive",
                "duration": "10 hours",
                "priority": "medium"
            }
        ],
        "projects": [
            {
                "title": f"Beginner {topic} Project",
                "description": f"Build a simple project to practice {topic} fundamentals",
                "difficulty": "easy",
                "estimated_hours": 8
            }
        ]
    })
    
    # Milestone 2: Intermediate Skills
    milestones.append({
        "title": f"Intermediate: Advanced {topic} Techniques",
        "duration_weeks": weeks_per_milestone,
        "description": f"Dive deeper into {topic} with advanced patterns, optimization, and real-world applications.",
        "skills": [
            "Advanced techniques and patterns",
            "Performance optimization",
            "Error handling and debugging",
            "Integration with other tools"
        ],
        "resources": [
            {
                "title": f"Advanced {topic} Masterclass",
                "url": "https://www.udemy.com/course/advanced",
                "type": "video",
                "duration": "20 hours",
                "priority": "high"
            },
            {
                "title": f"{topic} Design Patterns",
                "url": "https://refactoring.guru/design-patterns",
                "type": "article",
                "duration": "8 hours",
                "priority": "medium"
            },
            {
                "title": f"Real-World {topic} Projects on GitHub",
                "url": "https://github.com/topics/learning",
                "type": "code",
                "duration": "15 hours",
                "priority": "high"
            }
        ],
        "projects": [
            {
                "title": f"Intermediate {topic} Application",
                "description": f"Build a feature-rich application demonstrating advanced {topic} concepts",
                "difficulty": "medium",
                "estimated_hours": 20
            }
        ]
    })
    
    # Milestone 3: Expert Level
    milestones.append({
        "title": f"Mastery: {topic} Expert Skills",
        "duration_weeks": duration - (2 * weeks_per_milestone),
        "description": f"Master {topic} with production-ready skills, architecture design, and industry best practices.",
        "skills": [
            "Architecture and system design",
            "Production deployment",
            "Testing and CI/CD",
            "Industry best practices"
        ],
        "resources": [
            {
                "title": f"{topic} System Design Guide",
                "url": "https://github.com/donnemartin/system-design-primer",
                "type": "documentation",
                "duration": "25 hours",
                "priority": "high"
            },
            {
                "title": f"Production {topic} at Scale",
                "url": "https://www.youtube.com/watch?v=example",
                "type": "video",
                "duration": "12 hours",
                "priority": "high"
            },
            {
                "title": f"{topic} Community Forums",
                "url": "https://stackoverflow.com/questions/tagged/learning",
                "type": "community",
                "duration": "ongoing",
                "priority": "medium"
            }
        ],
        "projects": [
            {
                "title": f"Capstone: Production-Ready {topic} System",
                "description": f"Build and deploy a complete, production-ready application using {topic}",
                "difficulty": "hard",
                "estimated_hours": 40
            }
        ]
    })
    
    return {
        "topic": topic,
        "expertise_level": level,
        "duration_weeks": duration,
        "time_commitment": data['time_commitment'],
        "milestones": milestones,
        "generated_at": datetime.now().isoformat(),
        "total_milestones": len(milestones),
        "estimated_total_hours": sum(m.get('estimated_hours', 0) for m in milestones)
    }

@app.route('/result/<path_id>')
def result(path_id):
    """Display generated learning path"""
    path_data = None
    
    # Try database first
    if HAS_DB:
        try:
            learning_path = LearningPath.query.get(path_id)
            if learning_path:
                learning_path.views += 1
                db.session.commit()
                path_data = learning_path.to_dict()
        except:
            pass
    
    # Fallback to session
    if not path_data:
        session_paths = session.get('learning_paths', [])
        for path in session_paths:
            if path['id'] == path_id:
                path_data = path
                break
    
    if not path_data:
        flash('Learning path not found', 'error')
        return redirect(url_for('index'))
    
    return render_template('result.html', path=path_data)

@app.route('/api/paths/public')
def public_paths():
    """Get public learning paths"""
    if HAS_DB:
        try:
            paths = LearningPath.query.filter_by(is_public=True)\
                .order_by(LearningPath.created_at.desc())\
                .limit(20).all()
            return jsonify([p.to_dict() for p in paths])
        except:
            pass
    return jsonify([])

@app.route('/api/path/<path_id>/toggle-public', methods=['POST'])
def toggle_public(path_id):
    """Toggle path visibility"""
    if HAS_DB and current_user.is_authenticated:
        try:
            path = LearningPath.query.get(path_id)
            if path and path.user_id == current_user.id:
                path.is_public = not path.is_public
                db.session.commit()
                return jsonify({"success": True, "is_public": path.is_public})
        except:
            pass
    return jsonify({"error": "Unauthorized"}), 403

# ==============================================================================
# AUTH ROUTES (Enhanced)
# ==============================================================================

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login"""
    if request.method == 'POST':
        if HAS_DB:
            data = request.get_json() if request.is_json else request.form
            username = data.get('username')
            password = data.get('password')
            
            user = User.query.filter_by(username=username).first()
            if user and user.check_password(password):
                login_user(user)
                return jsonify({"success": True, "redirect": url_for('dashboard')})
            return jsonify({"error": "Invalid credentials"}), 401
        else:
            return jsonify({"error": "Authentication not available"}), 503
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        if HAS_DB:
            data = request.get_json() if request.is_json else request.form
            username = data.get('username')
            email = data.get('email')
            password = data.get('password')
            
            if User.query.filter_by(username=username).first():
                return jsonify({"error": "Username already exists"}), 400
            
            user = User(username=username, email=email)
            user.set_password(password)
            db.session.add(user)
            db.session.commit()
            
            login_user(user)
            return jsonify({"success": True, "redirect": url_for('dashboard')})
        else:
            return jsonify({"error": "Registration not available"}), 503
    return render_template('register.html')

@app.route('/logout')
def logout():
    """User logout"""
    if HAS_DB:
        logout_user()
    return redirect(url_for('index'))

# ==============================================================================
# WEBSOCKET EVENTS
# ==============================================================================

@socketio.on('connect')
def handle_connect():
    """Handle WebSocket connection"""
    print(f'Client connected: {request.sid}')
    emit('connected', {'message': 'Successfully connected to learning path generator'})

@socketio.on('disconnect')
def handle_disconnect():
    """Handle WebSocket disconnection"""
    print(f'Client disconnected: {request.sid}')

# ==============================================================================
# MAIN
# ==============================================================================

if __name__ == '__main__':
    port = int(os.getenv('PORT', 7860))
    
    print("\n" + "="*70)
    print("🚀 AI Learning Path Generator - Enhanced Edition")
    print("="*70)
    print(f"📍 Server running at: http://localhost:{port}")
    print(f"💾 Database: {'SQLite (Connected)' if HAS_DB else 'Session Storage (Fallback)'}")
    print(f"🔌 WebSocket: Enabled (Real-time updates)")
    print(f"🎨 Theme: Professional Red & White v2.1")
    print(f"👤 Created by: Your Name")
    print("="*70)
    print("\n✨ New Features:")
    print("   • Real-time progress updates during generation")
    print("   • Save and share learning paths")
    print("   • User dashboard with path history")
    print("   • Public path discovery")
    print("   • Enhanced UI with smooth animations")
    print("\n💡 Press CTRL+C to stop the server\n")
    
    # Run with SocketIO
    socketio.run(app, host='0.0.0.0', port=port, debug=True, allow_unsafe_werkzeug=True)
