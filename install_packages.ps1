# Install packages using the system Python
$python = "C:\Users\MY PC\AppData\Local\Programs\Python\Python312\python.exe"

Write-Host "Installing packages to user Python environment..." -ForegroundColor Yellow
Write-Host ""

$packages = @(
    "streamlit",
    "spacy",
    "nltk",
    "pdfplumber",
    "python-docx",
    "anthropic",
    "python-dotenv",
    "reportlab"
)

foreach ($package in $packages) {
    Write-Host "Installing $package..." -ForegroundColor Cyan
    & $python -m pip install --user $package --quiet
    if ($LASTEXITCODE -eq 0) {
        Write-Host "  ✓ $package installed" -ForegroundColor Green
    } else {
        Write-Host "  ✗ $package failed" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "Installation complete!" -ForegroundColor Green

# Download spaCy model
Write-Host ""
Write-Host "Downloading spaCy English model..." -ForegroundColor Yellow
& $python -m spacy download en_core_web_sm

Write-Host ""
Write-Host "Setup complete! Run: streamlit run app.py" -ForegroundColor Green
