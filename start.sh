#!/bin/bash

echo "🚀 Starting Image SEO Analyzer..."
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "📥 Installing dependencies..."
pip install -r requirements.txt --quiet

echo ""
echo "✅ Setup complete!"
echo ""
echo "🌐 Starting web server..."
echo "   Access the tool at: http://localhost:5000"
echo ""
echo "   Press Ctrl+C to stop the server"
echo ""

# Start Flask app
python app.py
