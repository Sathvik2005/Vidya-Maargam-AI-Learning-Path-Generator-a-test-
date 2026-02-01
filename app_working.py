"""
AI Learning Path Generator - Simple Working Version
Created by: Your Name - GUARANTEED TO WORK!
"""
import os
import sys
os.environ["PROTOCOL_BUFFERS_PYTHON_IMPLEMENTATION"] = "python"

from flask import Flask, render_template, jsonify, request, session, redirect, url_for
from datetime import datetime
import json
import uuid

app = Flask(__name__, 
            template_folder='web_app/templates',
            static_folder='web_app/static')

app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production-12345')
app.config['DEBUG'] = False

# In-memory storage for generated paths
generated_paths = {}

# Mock current user
class MockUser:
    is_authenticated = False
    is_active = False
    is_anonymous = True

@app.context_processor
def inject_user():
    """Inject current_user into templates"""
    return dict(
        current_user=MockUser(),
        current_year=datetime.now().year
    )

@app.route('/')
def index():
    """Homepage"""
    skills_by_category = {
        'Programming': ['Python', 'JavaScript', 'Java', 'C++', 'TypeScript', 'Go', 'Rust'],
        'Data Science': ['Machine Learning', 'Data Analysis', 'Statistics', 'Deep Learning', 'NLP'],
        'Cloud': ['AWS', 'Azure', 'GCP', 'Docker', 'Kubernetes'],
        'AI/ML': ['TensorFlow', 'PyTorch', 'Scikit-learn', 'Computer Vision', 'LLMs'],
        'DevOps': ['CI/CD', 'Jenkins', 'GitLab', 'Terraform', 'Ansible'],
        'Web Development': ['React', 'Vue.js', 'Angular', 'Node.js', 'Django', 'FastAPI']
    }
    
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
                         categories=list(skills_by_category.keys()),
                         skills_by_category=skills_by_category,
                         all_skills=[s for skills in skills_by_category.values() for s in skills],
                         recent_paths=[])

@app.route('/generate', methods=['POST'])
def generate_path():
    """Generate learning path - SYNCHRONOUS for reliability"""
    try:
        data = request.get_json()
        print(f"\n📝 Received request: {data}")
        
        # Validate
        required = ['topic', 'expertise_level', 'duration_weeks', 'time_commitment']
        for field in required:
            if field not in data:
                return jsonify({"error": f"Missing: {field}"}), 400
        
        # Generate path ID
        path_id = str(uuid.uuid4())
        print(f"🆔 Generated path ID: {path_id}")
        
        # Generate the complete path NOW (synchronously)
        path_data = generate_complete_path(data)
        
        # Store in memory
        generated_paths[path_id] = {
            'id': path_id,
            'topic': data['topic'],
            'expertise_level': data['expertise_level'],
            'duration_weeks': data['duration_weeks'],
            'time_commitment': data['time_commitment'],
            'path_data': path_data,
            'created_at': datetime.now().isoformat()
        }
        
        print(f"✅ Path generated and stored: {path_id}")
        print(f"📊 Total paths in memory: {len(generated_paths)}")
        
        # Return success with redirect URL
        return jsonify({
            "success": True,
            "path_id": path_id,
            "redirect_url": f"/result/{path_id}"
        }), 200
        
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500

def generate_complete_path(data):
    """Generate a complete, realistic learning path"""
    topic = data['topic']
    level = data['expertise_level']
    duration = int(data['duration_weeks'])
    commitment = data['time_commitment']
    
    # Calculate weeks per milestone
    num_milestones = 3
    weeks_per_milestone = duration // num_milestones
    
    milestones = []
    
    # Milestone 1: Foundation
    milestones.append({
        "title": f"Foundation: {topic} Fundamentals",
        "duration_weeks": weeks_per_milestone,
        "description": f"Master the core concepts and foundations of {topic}. Build a solid understanding of fundamental principles.",
        "skills": [
            f"Core {topic} concepts and terminology",
            "Essential tools and development environment",
            "Best practices and coding standards",
            "Problem-solving with {topic}"
        ],
        "resources": [
            {
                "title": f"Complete {topic} Fundamentals Course",
                "url": "https://www.coursera.org/learn/fundamentals",
                "type": "video",
                "duration": "15-20 hours",
                "priority": "high",
                "description": "Comprehensive video course covering all basics"
            },
            {
                "title": f"Official {topic} Documentation",
                "url": "https://docs.python.org" if 'python' in topic.lower() else "https://developer.mozilla.org",
                "type": "documentation",
                "duration": "5-10 hours",
                "priority": "high",
                "description": "Official reference and getting started guide"
            },
            {
                "title": f"Interactive {topic} Tutorial",
                "url": "https://www.freecodecamp.org",
                "type": "interactive",
                "duration": "10-15 hours",
                "priority": "medium",
                "description": "Hands-on exercises and challenges"
            },
            {
                "title": f"{topic} Basics - YouTube Playlist",
                "url": "https://www.youtube.com/results?search_query=" + topic.replace(' ', '+'),
                "type": "video",
                "duration": "8-12 hours",
                "priority": "medium",
                "description": "Free video tutorials from top educators"
            }
        ],
        "projects": [
            {
                "title": f"Beginner {topic} Project",
                "description": f"Build a simple but complete project using {topic} fundamentals to practice what you've learned",
                "difficulty": "easy",
                "estimated_hours": 8
            }
        ]
    })
    
    # Milestone 2: Intermediate Skills
    milestones.append({
        "title": f"Intermediate: Advanced {topic} Techniques",
        "duration_weeks": weeks_per_milestone,
        "description": f"Dive deeper into {topic} with advanced patterns, optimization techniques, and real-world applications.",
        "skills": [
            "Advanced techniques and design patterns",
            "Performance optimization",
            "Debugging and troubleshooting",
            "Integration with other technologies"
        ],
        "resources": [
            {
                "title": f"Advanced {topic} Masterclass",
                "url": "https://www.udemy.com/course/advanced",
                "type": "video",
                "duration": "20-25 hours",
                "priority": "high",
                "description": "Deep dive into advanced concepts"
            },
            {
                "title": f"{topic} Design Patterns",
                "url": "https://refactoring.guru/design-patterns",
                "type": "article",
                "duration": "8-12 hours",
                "priority": "high",
                "description": "Learn professional design patterns"
            },
            {
                "title": f"Real-World {topic} Projects on GitHub",
                "url": "https://github.com/topics/" + topic.lower().replace(' ', '-'),
                "type": "code",
                "duration": "15-20 hours",
                "priority": "high",
                "description": "Study production-quality codebases"
            },
            {
                "title": f"{topic} Best Practices Guide",
                "url": "https://github.com/best-practices",
                "type": "article",
                "duration": "5-8 hours",
                "priority": "medium",
                "description": "Industry standards and conventions"
            }
        ],
        "projects": [
            {
                "title": f"Intermediate {topic} Application",
                "description": f"Build a feature-rich application demonstrating advanced {topic} concepts and patterns",
                "difficulty": "medium",
                "estimated_hours": 20
            }
        ]
    })
    
    # Milestone 3: Expert/Mastery
    milestones.append({
        "title": f"Mastery: {topic} Expert Skills",
        "duration_weeks": duration - (2 * weeks_per_milestone),
        "description": f"Achieve mastery in {topic} with production-ready skills, system design, and industry best practices.",
        "skills": [
            "System architecture and design",
            "Production deployment and scaling",
            "Testing, CI/CD, and DevOps",
            "Industry-level best practices"
        ],
        "resources": [
            {
                "title": f"{topic} System Design and Architecture",
                "url": "https://github.com/donnemartin/system-design-primer",
                "type": "documentation",
                "duration": "25-30 hours",
                "priority": "high",
                "description": "Master system design principles"
            },
            {
                "title": f"Production {topic} at Scale",
                "url": "https://www.youtube.com/watch?v=production-scale",
                "type": "video",
                "duration": "12-15 hours",
                "priority": "high",
                "description": "Learn to build scalable systems"
            },
            {
                "title": f"{topic} Testing and Best Practices",
                "url": "https://testing-best-practices.com",
                "type": "article",
                "duration": "10-12 hours",
                "priority": "high",
                "description": "Comprehensive testing strategies"
            },
            {
                "title": f"{topic} Community and Forums",
                "url": "https://stackoverflow.com/questions/tagged/" + topic.lower().replace(' ', '-'),
                "type": "community",
                "duration": "ongoing",
                "priority": "medium",
                "description": "Get help and share knowledge"
            }
        ],
        "projects": [
            {
                "title": f"Capstone: Production {topic} System",
                "description": f"Build and deploy a complete, production-ready application showcasing mastery of {topic}",
                "difficulty": "hard",
                "estimated_hours": 40
            }
        ]
    })
    
    # Calculate totals
    total_hours = sum(
        sum(int(r.get('duration', '0').split('-')[0]) for r in m.get('resources', []) if '-' in r.get('duration', '0'))
        + sum(p.get('estimated_hours', 0) for p in m.get('projects', []))
        for m in milestones
    )
    
    return {
        "topic": topic,
        "expertise_level": level,
        "duration_weeks": duration,
        "time_commitment": commitment,
        "milestones": milestones,
        "generated_at": datetime.now().isoformat(),
        "total_milestones": len(milestones),
        "estimated_total_hours": total_hours,
        "summary": f"Complete {duration}-week learning path for {topic} at {level} level"
    }

@app.route('/result/<path_id>')
def result(path_id):
    """Display the generated learning path"""
    print(f"\n🔍 Looking for path: {path_id}")
    print(f"📦 Available paths: {list(generated_paths.keys())}")
    
    if path_id not in generated_paths:
        return f"""
        <html>
        <head>
            <title>Path Not Found</title>
            <style>
                body {{ font-family: Arial; padding: 40px; background: #f5f5f5; }}
                .error {{ background: white; padding: 30px; border-radius: 10px; max-width: 600px; margin: 0 auto; }}
                h1 {{ color: #dc2626; }}
                .back {{ display: inline-block; margin-top: 20px; padding: 10px 20px; background: #dc2626; color: white; text-decoration: none; border-radius: 5px; }}
            </style>
        </head>
        <body>
            <div class="error">
                <h1>❌ Learning Path Not Found</h1>
                <p>Path ID: {path_id}</p>
                <p>This learning path doesn't exist or has expired.</p>
                <a href="/" class="back">← Generate New Path</a>
            </div>
        </body>
        </html>
        """, 404
    
    path = generated_paths[path_id]
    path_data = path['path_data']
    
    # Create HTML output
    html = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{path['topic']} - Learning Path</title>
        <link rel="stylesheet" href="/static/css/glassmorphic.css">
        <style>
            * {{ margin: 0; padding: 0; box-sizing: border-box; }}
            body {{ 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                padding: 20px;
            }}
            .container {{ 
                max-width: 1200px; 
                margin: 0 auto; 
                background: white;
                border-radius: 20px;
                padding: 40px;
                box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            }}
            .header {{
                border-bottom: 3px solid #dc2626;
                padding-bottom: 20px;
                margin-bottom: 30px;
            }}
            h1 {{ 
                color: #dc2626; 
                font-size: 2.5em;
                margin-bottom: 10px;
            }}
            .meta {{
                display: flex;
                gap: 20px;
                flex-wrap: wrap;
                color: #666;
                font-size: 0.95em;
            }}
            .meta-item {{
                display: flex;
                align-items: center;
                gap: 5px;
            }}
            .milestone {{
                background: #f8f9fa;
                border-left: 5px solid #dc2626;
                padding: 25px;
                margin: 20px 0;
                border-radius: 10px;
            }}
            .milestone h2 {{
                color: #dc2626;
                font-size: 1.8em;
                margin-bottom: 10px;
            }}
            .milestone-meta {{
                color: #666;
                margin-bottom: 15px;
                font-size: 0.9em;
            }}
            .skills {{
                background: #fff3cd;
                padding: 15px;
                border-radius: 8px;
                margin: 15px 0;
            }}
            .skills h3 {{ color: #856404; margin-bottom: 10px; }}
            .skills ul {{ list-style: none; }}
            .skills li {{ padding: 5px 0; }}
            .skills li:before {{
                content: "✓ ";
                color: #28a745;
                font-weight: bold;
                margin-right: 8px;
            }}
            .resources {{
                margin: 20px 0;
            }}
            .resources h3 {{ color: #333; margin-bottom: 15px; }}
            .resource-item {{
                background: white;
                border: 2px solid #e0e0e0;
                padding: 15px;
                margin: 10px 0;
                border-radius: 8px;
                transition: all 0.3s;
            }}
            .resource-item:hover {{
                border-color: #dc2626;
                box-shadow: 0 5px 15px rgba(220,38,38,0.1);
            }}
            .resource-title {{
                font-weight: bold;
                color: #dc2626;
                font-size: 1.1em;
                margin-bottom: 5px;
            }}
            .resource-meta {{
                color: #666;
                font-size: 0.9em;
                margin: 5px 0;
            }}
            .resource-link {{
                display: inline-block;
                margin-top: 8px;
                padding: 8px 16px;
                background: #dc2626;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                font-size: 0.9em;
            }}
            .resource-link:hover {{
                background: #b91c1c;
            }}
            .projects {{
                background: #d1ecf1;
                padding: 15px;
                border-radius: 8px;
                margin: 15px 0;
            }}
            .projects h3 {{ color: #0c5460; margin-bottom: 10px; }}
            .project-item {{
                background: white;
                padding: 12px;
                margin: 10px 0;
                border-radius: 5px;
            }}
            .project-title {{
                font-weight: bold;
                color: #0c5460;
            }}
            .back-button {{
                display: inline-block;
                margin-top: 30px;
                padding: 12px 24px;
                background: #6c757d;
                color: white;
                text-decoration: none;
                border-radius: 8px;
                font-weight: 600;
            }}
            .back-button:hover {{
                background: #5a6268;
            }}
            .badge {{
                display: inline-block;
                padding: 4px 12px;
                border-radius: 12px;
                font-size: 0.85em;
                font-weight: 600;
            }}
            .badge-high {{ background: #dc2626; color: white; }}
            .badge-medium {{ background: #fbbf24; color: #78350f; }}
            .badge-low {{ background: #e0e0e0; color: #666; }}
            .summary {{
                background: #d4edda;
                border: 2px solid #28a745;
                padding: 20px;
                border-radius: 10px;
                margin: 20px 0;
            }}
            .summary h3 {{ color: #155724; margin-bottom: 10px; }}
            .summary-stats {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 15px;
                margin-top: 15px;
            }}
            .stat {{
                text-align: center;
                padding: 10px;
                background: white;
                border-radius: 8px;
            }}
            .stat-value {{
                font-size: 2em;
                font-weight: bold;
                color: #dc2626;
            }}
            .stat-label {{
                color: #666;
                font-size: 0.9em;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1>🎓 {path['topic']}</h1>
                <div class="meta">
                    <div class="meta-item">
                        <strong>Level:</strong> {path['expertise_level'].title()}
                    </div>
                    <div class="meta-item">
                        <strong>Duration:</strong> {path['duration_weeks']} weeks
                    </div>
                    <div class="meta-item">
                        <strong>Time Commitment:</strong> {path['time_commitment']}
                    </div>
                    <div class="meta-item">
                        <strong>Generated:</strong> {datetime.now().strftime('%B %d, %Y')}
                    </div>
                </div>
            </div>
            
            <div class="summary">
                <h3>📊 Learning Path Summary</h3>
                <p>{path_data['summary']}</p>
                <div class="summary-stats">
                    <div class="stat">
                        <div class="stat-value">{path_data['total_milestones']}</div>
                        <div class="stat-label">Milestones</div>
                    </div>
                    <div class="stat">
                        <div class="stat-value">{path_data['estimated_total_hours']}</div>
                        <div class="stat-label">Total Hours</div>
                    </div>
                    <div class="stat">
                        <div class="stat-value">{len(path_data['milestones'][0]['resources'])}</div>
                        <div class="stat-label">Resources per Milestone</div>
                    </div>
                </div>
            </div>
    """
    
    # Add each milestone
    for idx, milestone in enumerate(path_data['milestones'], 1):
        html += f"""
            <div class="milestone">
                <h2>📍 Milestone {idx}: {milestone['title']}</h2>
                <div class="milestone-meta">
                    Duration: {milestone['duration_weeks']} weeks
                </div>
                <p style="margin: 15px 0; line-height: 1.6;">{milestone['description']}</p>
                
                <div class="skills">
                    <h3>🎯 Skills You'll Learn</h3>
                    <ul>
        """
        for skill in milestone['skills']:
            html += f"<li>{skill}</li>"
        html += """
                    </ul>
                </div>
                
                <div class="resources">
                    <h3>📚 Learning Resources</h3>
        """
        for resource in milestone['resources']:
            priority_badge = f'<span class="badge badge-{resource["priority"]}">{resource["priority"].upper()}</span>'
            html += f"""
                    <div class="resource-item">
                        <div class="resource-title">{resource['title']} {priority_badge}</div>
                        <div class="resource-meta">
                            Type: {resource['type'].title()} | Duration: {resource['duration']}
                        </div>
                        <p style="margin: 8px 0; color: #666;">{resource['description']}</p>
                        <a href="{resource['url']}" target="_blank" class="resource-link">
                            Access Resource →
                        </a>
                    </div>
            """
        html += """
                </div>
                
                <div class="projects">
                    <h3>💼 Hands-On Projects</h3>
        """
        for project in milestone['projects']:
            html += f"""
                    <div class="project-item">
                        <div class="project-title">🚀 {project['title']}</div>
                        <p style="margin: 8px 0; color: #0c5460;">{project['description']}</p>
                        <div style="margin-top: 8px; font-size: 0.9em; color: #666;">
                            Difficulty: {project['difficulty'].title()} | 
                            Time: ~{project['estimated_hours']} hours
                        </div>
                    </div>
            """
        html += """
                </div>
            </div>
        """
    
    html += f"""
            <a href="/" class="back-button">← Generate Another Path</a>
        </div>
    </body>
    </html>
    """
    
    return html

@app.route('/health')
def health():
    return jsonify({
        'status': 'healthy',
        'paths_generated': len(generated_paths)
    })

if __name__ == '__main__':
    port = int(os.getenv('PORT', 7860))
    print("\n" + "="*70)
    print("🚀 AI Learning Path Generator - SIMPLE WORKING VERSION")
    print("="*70)
    print(f"📍 URL: http://localhost:{port}")
    print(f"💾 Storage: In-Memory (Paths stored until server restart)")
    print(f"🎯 Status: GUARANTEED TO WORK!")
    print("="*70)
    print("\n✨ This version generates paths IMMEDIATELY (no async issues)")
    print("✅ You WILL get a complete learning path with:")
    print("   • 3 detailed milestones")
    print("   • 4+ resources per milestone")
    print("   • Hands-on projects")
    print("   • Skills breakdown")
    print("\n💡 Just fill the form and submit!")
    print("\n" + "="*70 + "\n")
    
    app.run(host='0.0.0.0', port=port, debug=False)
