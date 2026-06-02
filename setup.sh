#!/bin/bash

# Instagram AI Poster - Setup Script
# Instala todo lo necesario para ejecutar el proyecto

echo "🚀 Instagram AI Poster - Setup"
echo "=============================="
echo ""

# Check Python version
echo "✓ Checking Python version..."
python3 --version

# Create virtual environment
echo ""
echo "✓ Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo ""
echo "✓ Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo ""
echo "✓ Installing dependencies..."
pip install -r requirements.txt

# Create .env if it doesn't exist
echo ""
echo "✓ Checking .env file..."
if [ ! -f .env ]; then
    cp .env.example .env
    echo "  ⚠️  Created .env file - please edit with your credentials"
else
    echo "  ✓ .env already exists"
fi

echo ""
echo "=============================="
echo "✅ Setup completed!"
echo ""
echo "Next steps:"
echo "1. Edit .env with your credentials:"
echo "   - OPENAI_API_KEY"
echo "   - INSTAGRAM_ACCESS_TOKEN"
echo "   - INSTAGRAM_ACCOUNT_ID"
echo ""
echo "2. Test the setup:"
echo "   source venv/bin/activate"
echo "   python main.py"
echo ""
echo "3. (Optional) Setup daily automation with cron:"
echo "   crontab -e"
echo "   Add: 0 9 * * * /full/path/venv/bin/python /full/path/main.py"
echo ""
echo "=============================="
