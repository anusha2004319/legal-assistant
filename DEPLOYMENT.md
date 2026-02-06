# DEPLOYMENT GUIDE

## Quick Start for Windows

### Step 1: Verify Python Installation
```powershell
python --version  # Should be 3.9 or higher
```

### Step 2: Navigate to Project Directory
```powershell
cd "C:\Users\MY PC\OneDrive\Documents\Python Scripts\legal_assistant"
```

### Step 3: Create & Configure Environment

#### Option A: Using PowerShell Script (Recommended)
```powershell
.\setup.ps1
```

#### Option B: Manual Setup
```powershell
# Create virtual environment (if not already done)
python -m venv venv

# Activate virtual environment (Windows PowerShell with ExecutionPolicy issue requires manual activation)
# Use full Python path instead:
$python = ".\venv\Scripts\python.exe"

# Install dependencies
& $python -m pip install -r requirements-simple.txt

# Install spaCy model
& $python -m spacy download en_core_web_sm

# Create .env file (copy from .env.example and add API keys)
Copy-Item ".env.example" ".env"
# Edit .env with your ANTHROPIC_API_KEY and OPENAI_API_KEY
```

### Step 4: Configure API Keys
1. Open `.env` file in the project root
2. Add your API keys:
   ```
   ANTHROPIC_API_KEY=your_api_key_here
   OPENAI_API_KEY=your_api_key_here (optional)
   ```

### Step 5: Download spaCy Model
```powershell
& "venv\Scripts\python.exe" -m spacy download en_core_web_sm
```

### Step 6: Run the Application
```powershell
& "venv\Scripts\streamlit.exe" run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Troubleshooting

### PowerShell ExecutionPolicy Error
If you get "running scripts is disabled on this system":
- Use the full Python path in commands: `& ".\venv\Scripts\python.exe"` instead of activating venv
- Or run PowerShell as Administrator and execute: `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser`

### Missing Packages
If you get import errors, install individually:
```powershell
$python = ".\venv\Scripts\python.exe"
& $python -m pip install streamlit spacy nltk pdfplumber python-docx anthropic
```

### API Key Issues
- Ensure .env file exists in the project root directory
- Verify API keys are correctly set in .env
- Check API key validity with provider (Anthropic/OpenAI)

### Port Already in Use
If port 8501 is already in use:
```powershell
& "venv\Scripts\streamlit.exe" run app.py --server.port 8502
```

## Project Structure
```
legal_assistant/
├── app.py                 # Main Streamlit application
├── config.py              # Configuration and constants
├── modules/               # Core analysis modules
│   ├── contract_analyzer.py
│   ├── risk_assessment.py
│   ├── llm_explainer.py
│   └── report_generator.py
├── utils/                 # Utility modules
│   ├── document_processor.py
│   ├── text_normalizer.py
│   └── logger.py
├── data/                  # Data files
│   ├── templates.json
│   └── indian_law_references.json
├── venv/                  # Virtual environment
├── .env                   # Environment variables (create from .env.example)
└── requirements-simple.txt # Python dependencies
```

## Features
- ✅ Multi-format contract analysis (PDF, DOCX, TXT)
- ✅ Automated risk assessment with 0-100 scoring
- ✅ AI-powered clause explanations (Claude/GPT-4)
- ✅ Indian law compliance checking
- ✅ Contract type classification
- ✅ Clause extraction and entity recognition
- ✅ Multi-format report generation (PDF, JSON, DOCX, TXT)
- ✅ Hindi-to-Roman transliteration support
- ✅ GDPR-compliant audit logging

## System Requirements
- Python 3.9 or higher
- 2GB RAM minimum
- 500MB disk space (including models)
- Internet connection (for API calls)
- Windows, macOS, or Linux

## Support
For issues or questions, refer to:
- START_HERE.md - Quick overview
- README.md - Comprehensive documentation
- example_usage.py - Code examples
- QUICK_REFERENCE.py - API reference

---
**Last Updated**: February 6, 2026
