# Instagram AI Poster - Setup Script (Windows PowerShell)

Write-Host "🚀 Instagram AI Poster - Setup (Windows)" -ForegroundColor Green
Write-Host "======================================" -ForegroundColor Green
Write-Host ""

# Check Python version
Write-Host "✓ Checking Python version..." -ForegroundColor Blue
python --version

# Create virtual environment
Write-Host ""
Write-Host "✓ Creating virtual environment..." -ForegroundColor Blue
python -m venv venv

# Activate virtual environment
Write-Host ""
Write-Host "✓ Activating virtual environment..." -ForegroundColor Blue
& ".\venv\Scripts\Activate.ps1"

# Install requirements
Write-Host ""
Write-Host "✓ Installing dependencies..." -ForegroundColor Blue
pip install -r requirements.txt

# Create .env if it doesn't exist
Write-Host ""
Write-Host "✓ Checking .env file..." -ForegroundColor Blue
if (!(Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "  ⚠️  Created .env file - please edit with your credentials" -ForegroundColor Yellow
} else {
    Write-Host "  ✓ .env already exists" -ForegroundColor Green
}

Write-Host ""
Write-Host "======================================" -ForegroundColor Green
Write-Host "✅ Setup completed!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Edit .env with your credentials:"
Write-Host "   - OPENAI_API_KEY"
Write-Host "   - INSTAGRAM_ACCESS_TOKEN"
Write-Host "   - INSTAGRAM_ACCOUNT_ID"
Write-Host ""
Write-Host "2. Test the setup:"
Write-Host "   .\venv\Scripts\Activate.ps1"
Write-Host "   python main.py"
Write-Host ""
Write-Host "3. (Optional) Setup daily automation with Task Scheduler"
Write-Host "   See README.md for instructions"
Write-Host ""
Write-Host "======================================" -ForegroundColor Green
