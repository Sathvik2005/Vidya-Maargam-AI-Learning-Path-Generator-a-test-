@echo off
REM AI Learning Path Generator - Quick Setup Script
REM Version 2.0

echo ========================================
echo AI Learning Path Generator - Setup
echo Professional Red & White Theme
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from python.org
    pause
    exit /b 1
)

echo [1/5] Python detected
echo.

REM Check if .env file exists
if not exist .env (
    if exist .env.example (
        echo [2/5] Creating .env from .env.example
        copy .env.example .env
        echo.
        echo [!] Please edit .env file and add your API keys:
        echo     - OPENAI_API_KEY
        echo     - SECRET_KEY
        echo     - DEFAULT_PROVIDER
        echo.
    ) else (
        echo [2/5] Creating new .env file
        echo # AI Learning Path Generator Configuration > .env
        echo OPENAI_API_KEY=your_openai_key_here >> .env
        echo DEEPSEEK_API_KEY=your_deepseek_key_here >> .env
        echo SECRET_KEY=your_secret_key_here >> .env
        echo DEFAULT_PROVIDER=openai >> .env
        echo.
        echo [!] Please edit .env file and add your API keys
        echo.
    )
) else (
    echo [2/5] .env file already exists
    echo.
)

REM Install dependencies
echo [3/5] Installing dependencies...
echo This may take a few minutes...
pip install -r requirements.txt
if %errorlevel% neq 0 (
    echo [ERROR] Failed to install dependencies
    pause
    exit /b 1
)
echo.

REM Initialize database
echo [4/5] Initializing database...
python init_db.py
if %errorlevel% neq 0 (
    echo [WARNING] Database initialization had issues
    echo You may need to run 'python init_db.py' manually
    echo.
) else (
    echo Database initialized successfully
    echo.
)

REM Create necessary directories
echo [5/5] Creating required directories...
if not exist vector_db mkdir vector_db
if not exist learning_paths mkdir learning_paths
if not exist "web_app\learning_paths" mkdir "web_app\learning_paths"
if not exist "web_app\anonymous_paths" mkdir "web_app\anonymous_paths"
echo Directories created
echo.

echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the application:
echo   python run.py
echo.
echo Then open your browser to:
echo   http://localhost:7860
echo.
echo Before running, make sure you have:
echo   - Updated .env with your API keys
echo   - Chosen your LLM provider
echo.
echo For more information, see README.md
echo ========================================
echo.
pause
