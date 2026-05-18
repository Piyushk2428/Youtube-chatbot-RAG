@echo off
REM Quick start script for YouTube RAG Chatbot (Windows)

echo.
echo 🎥 YouTube RAG Chatbot - Quick Start
echo ====================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Please install Python 3.8+
    pause
    exit /b 1
)

for /f "tokens=*" %%i in ('python --version') do set PYTHON_VERSION=%%i
echo ✅ Python found: %PYTHON_VERSION%
echo.

REM Create virtual environment
echo 📦 Creating virtual environment...
python -m venv venv

REM Activate virtual environment
echo 🔧 Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo 📚 Installing dependencies...
pip install -q -r requirements.txt

REM Create .env if not exists
if not exist .env (
    echo 📝 Creating .env file...
    copy .env.example .env
    echo.
    echo ⚠️  IMPORTANT: Edit .env and add your OpenAI API key:
    echo    OPENAI_API_KEY=sk-...
    echo.
)

REM Start Streamlit
echo.
echo ✨ Starting Streamlit app...
echo    Open browser to: http://localhost:8501
echo.

streamlit run app.py
pause
