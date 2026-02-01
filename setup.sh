#!/bin/bash
# AI Learning Path Generator - Quick Setup Script
# Version 2.0

echo "========================================"
echo "AI Learning Path Generator - Setup"
echo "Professional Red & White Theme"
echo "========================================"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 is not installed or not in PATH"
    echo "Please install Python 3.8 or higher"
    exit 1
fi

echo "[1/5] Python detected: $(python3 --version)"
echo ""

# Check if .env file exists
if [ ! -f .env ]; then
    if [ -f .env.example ]; then
        echo "[2/5] Creating .env from .env.example"
        cp .env.example .env
        echo ""
        echo "[!] Please edit .env file and add your API keys:"
        echo "    - OPENAI_API_KEY"
        echo "    - SECRET_KEY"
        echo "    - DEFAULT_PROVIDER"
        echo ""
    else
        echo "[2/5] Creating new .env file"
        cat > .env << EOF
# AI Learning Path Generator Configuration
OPENAI_API_KEY=your_openai_key_here
DEEPSEEK_API_KEY=your_deepseek_key_here
SECRET_KEY=your_secret_key_here
DEFAULT_PROVIDER=openai
EOF
        echo ""
        echo "[!] Please edit .env file and add your API keys"
        echo ""
    fi
else
    echo "[2/5] .env file already exists"
    echo ""
fi

# Install dependencies
echo "[3/5] Installing dependencies..."
echo "This may take a few minutes..."
pip3 install -r requirements.txt
if [ $? -ne 0 ]; then
    echo "[ERROR] Failed to install dependencies"
    exit 1
fi
echo ""

# Initialize database
echo "[4/5] Initializing database..."
python3 init_db.py
if [ $? -ne 0 ]; then
    echo "[WARNING] Database initialization had issues"
    echo "You may need to run 'python3 init_db.py' manually"
    echo ""
else
    echo "Database initialized successfully"
    echo ""
fi

# Create necessary directories
echo "[5/5] Creating required directories..."
mkdir -p vector_db
mkdir -p learning_paths
mkdir -p web_app/learning_paths
mkdir -p web_app/anonymous_paths
echo "Directories created"
echo ""

echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To start the application:"
echo "  python3 run.py"
echo ""
echo "Then open your browser to:"
echo "  http://localhost:7860"
echo ""
echo "Before running, make sure you have:"
echo "  - Updated .env with your API keys"
echo "  - Chosen your LLM provider"
echo ""
echo "For more information, see README.md"
echo "========================================"
echo ""
