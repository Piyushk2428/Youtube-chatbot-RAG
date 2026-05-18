#!/bin/bash
# Quick start script for YouTube RAG Chatbot

echo "🎥 YouTube RAG Chatbot - Quick Start"
echo "===================================="
echo ""

# Check Python
if ! command -v python &> /dev/null; then
    echo "❌ Python not found. Please install Python 3.8+"
    exit 1
fi

echo "✅ Python found: $(python --version)"
echo ""

# Create virtual environment
echo "📦 Creating virtual environment..."
python -m venv venv

# Activate virtual environment
echo "🔧 Activating virtual environment..."
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" ]]; then
    source venv/Scripts/activate
else
    source venv/bin/activate
fi

# Install dependencies
echo "📚 Installing dependencies..."
pip install -q -r requirements.txt

# Create .env if not exists
if [ ! -f .env ]; then
    echo "📝 Creating .env file..."
    cp .env.example .env
    echo ""
    echo "⚠️  IMPORTANT: Edit .env and add your OpenAI API key:"
    echo "   OPENAI_API_KEY=sk-..."
    echo ""
fi

# Start Streamlit
echo ""
echo "✨ Starting Streamlit app..."
echo "   Open browser to: http://localhost:8501"
echo ""

streamlit run app.py
