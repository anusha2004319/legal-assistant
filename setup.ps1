# Legal Assistant Setup Script
# This script sets up the Python environment and installs dependencies

Write-Host "Legal Assistant Setup Script" -ForegroundColor Green
Write-Host "==============================" -ForegroundColor Green
Write-Host ""

# Check Python version
Write-Host "Checking Python installation..." -ForegroundColor Yellow
python --version

# Create virtual environment if it doesn't exist
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv venv
    Write-Host "Virtual environment created!" -ForegroundColor Green
} else {
    Write-Host "Virtual environment already exists" -ForegroundColor Cyan
}

# Define Python executable path
$python = ".\venv\Scripts\python.exe"
$pip = ".\venv\Scripts\pip.exe"

# Upgrade pip
Write-Host "" -ForegroundColor Yellow
Write-Host "Upgrading pip..." -ForegroundColor Yellow
& $python -m pip install --upgrade pip

# Install core dependencies
Write-Host "" -ForegroundColor Yellow
Write-Host "Installing core dependencies..." -ForegroundColor Yellow
$packages = @(
    "streamlit==1.28.1",
    "python-dotenv==1.0.0",
    "spacy==3.7.2",
    "nltk==3.8.1",
    "pdfplumber==0.10.3",
    "python-docx==0.8.11",
    "anthropic==0.7.8",
    "openai==1.3.8",
    "reportlab==4.0.7",
    "PyPDF2==3.0.1"
)

foreach ($package in $packages) {
    Write-Host "Installing $package..." -ForegroundColor Cyan
    & $python -m pip install $package
}

Write-Host "" -ForegroundColor Green
Write-Host "Installation complete!" -ForegroundColor Green
Write-Host "" -ForegroundColor Yellow
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Create .env file with your API keys"
Write-Host "2. Run: streamlit run app.py"
Write-Host ""
