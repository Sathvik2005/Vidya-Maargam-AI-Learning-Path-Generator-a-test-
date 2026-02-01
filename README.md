# Vidya Maargam - AI Learning Path Generator

Transform your learning journey with AI-powered personalized roadmaps

## Overview

Vidya Maargam is an intelligent learning path generator that creates customized educational roadmaps tailored to your expertise level, time commitment, and learning goals. Whether you're a beginner diving into a new field or an expert looking to master advanced concepts, our AI-driven platform curates comprehensive learning experiences with resources, milestones, and hands-on projects.

## Features

### Core Functionality
- **Personalized Learning Paths**: Generate custom roadmaps based on your topic, expertise level, and available time
- **Intelligent Milestone Planning**: Break down complex subjects into achievable milestones
- **Curated Resources**: Get handpicked courses, tutorials, documentation, and practice platforms
- **Project-Based Learning**: Each milestone includes practical projects to reinforce concepts
- **Skills Tracking**: Comprehensive breakdown of skills you'll acquire at each stage

### User Experience
- **Glassmorphic Design**: Modern, clean interface with professional aesthetics
- **Real-Time Generation**: Immediate path creation with progress indicators
- **Responsive Layout**: Seamlessly adapts to desktop, tablet, and mobile devices
- **Dark Mode Support**: Easy on the eyes with theme switching capability
- **Category-Based Topics**: Organized skill selection across Development, Data Science, Business, Creative, and more

## Technology Stack

### Backend
- **Flask**: Lightweight Python web framework
- **Python 3.12**: Modern Python runtime
- **In-Memory Storage**: Fast, simple data persistence for generated paths

### Frontend
- **Tailwind CSS**: Utility-first CSS framework for rapid UI development
- **Glassmorphic Design**: Contemporary blur effects and transparency
- **Vanilla JavaScript**: No framework overhead, pure performance
- **Marked.js**: Markdown rendering for rich content display

### Design System
- **Primary Color**: Deep Red (#dc2626)
- **Typography**: Inter font family for modern readability
- **Spacing**: Consistent 8px base unit scaling system
- **Animations**: Smooth transitions with 0.3s timing
- **Shadows**: Layered depth with subtle blur effects

## Getting Started

### Prerequisites
- Python 3.12 or higher
- pip (Python package installer)
- Git

### Installation

1. Clone the repository:
```bash
git clone https://github.com/Sathvik2005/Vidya-Maargam-AI-Learning-Path-Generator-a-test-.git
cd Vidya-Maargam-AI-Learning-Path-Generator-a-test-
```

2. Create and activate virtual environment:

**Windows:**
```bash
python -m venv .venv
.venv\Scripts\activate
```

**macOS/Linux:**
```bash
python -m venv .venv
source .venv/bin/activate
```

3. Install dependencies:
```bash
pip install -r requirements-working.txt
```

### Running the Application

**Simple Mode (Recommended):**
```bash
python app_working.py
```

The application will start on `http://localhost:7860`

**Alternative Method:**
```bash
python run_simple.py
```

### Usage

1. Navigate to `http://localhost:7860` in your web browser
2. Select your learning topic from the categorized list or enter a custom topic
3. Choose your current expertise level (Beginner, Intermediate, Advanced, Expert)
4. Set your desired duration (4-52 weeks)
5. Select your time commitment (Minimal, Moderate, Substantial, Intensive)
6. Click "Generate Learning Path" and watch the AI create your personalized roadmap
7. Review your comprehensive learning path with milestones, resources, and projects

## Project Structure

```
ai-learning-path-generator/
├── app_working.py              # Main application (synchronous, stable)
├── app.py                      # Enhanced version with WebSocket support
├── run_simple.py              # Simple Flask runner
├── requirements-working.txt    # Production dependencies
├── requirements-enhanced.txt   # Enhanced features dependencies
├── web_app/
│   ├── templates/
│   │   ├── index.html         # Main landing page and form
│   │   ├── result.html        # Learning path display page
│   │   ├── login.html         # User authentication
│   │   └── register.html      # User registration
│   └── static/
│       ├── css/
│       │   └── glassmorphic.css  # Custom glassmorphic styles
│       └── js/
│           ├── theme.js       # Dark/light mode toggle
│           └── realtime.js    # WebSocket client (enhanced version)
├── docs/                      # Additional documentation
├── tests/                     # Test suites
└── README.md                  # You are here
```

## API Endpoints

### `GET /`
Returns the main landing page with the learning path generation form.

### `POST /generate`
Generates a personalized learning path.

**Request Body:**
```json
{
  "topic": "Python Programming",
  "expertise_level": "beginner",
  "duration_weeks": 12,
  "time_commitment": "moderate"
}
```

**Response:**
```json
{
  "success": true,
  "path_id": "uuid-string",
  "redirect_url": "/result/{path_id}"
}
```

### `GET /result/<path_id>`
Displays the generated learning path with full details.

## Development

### Architecture Decisions

**Why Synchronous Generation?**
The `app_working.py` file uses synchronous path generation instead of async/WebSocket for maximum reliability and simplicity. This ensures every request gets a complete response without timing issues or session storage complexity.

**Why In-Memory Storage?**
For this version, we use in-memory dictionaries to store generated paths. This eliminates database dependencies and makes the application lightweight and portable. Paths persist until server restart, which is acceptable for a demonstration and testing environment.

**Why Glassmorphic Design?**
Modern glassmorphic UI creates a premium feel while maintaining professional credibility. The semi-transparent cards with blur effects provide visual depth and hierarchy, making the interface both beautiful and functional.

### Testing

Run the automated test suite:
```bash
python test_simple.py
```

This will verify the `/generate` endpoint responds correctly and creates valid learning paths.

## Deployment

### Local Development
The application runs perfectly on localhost with the built-in Flask development server. Suitable for testing and demonstration purposes.

### Production Considerations
For production deployment, consider:
- Using a production WSGI server (Gunicorn, uWSGI)
- Adding persistent database (PostgreSQL, MySQL)
- Implementing user authentication
- Adding rate limiting
- Setting up proper logging
- Configuring environment variables
- Using a reverse proxy (Nginx, Apache)

## Troubleshooting

**Server won't start:**
- Check if port 7860 is already in use
- Verify Python 3.12+ is installed: `python --version`
- Ensure virtual environment is activated
- Reinstall dependencies: `pip install -r requirements-working.txt`

**Form submission doesn't work:**
- Check browser console for JavaScript errors
- Verify server is running at `http://localhost:7860`
- Clear browser cache and reload
- Try a different browser

**No output generated:**
- Check server terminal for error messages
- Verify all form fields are filled correctly
- Try with simpler topic names
- Restart the server

## Contributing

Contributions are welcome! If you'd like to improve Vidya Maargam, please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Acknowledgments

- Inspired by the need for personalized learning experiences
- Built with modern web technologies and design principles
- Glassmorphic design trends from the creative community
- Tailwind CSS for rapid prototyping and consistent styling

## Contact

**Developer:** Sathvik  
**Repository:** [Vidya Maargam AI Learning Path Generator](https://github.com/Sathvik2005/Vidya-Maargam-AI-Learning-Path-Generator-a-test-)

---

Built with dedication to make learning more accessible and personalized for everyone.
