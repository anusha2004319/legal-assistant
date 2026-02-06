# QUICK START GUIDE
## Legal Assistant - AI-Powered Contract Analysis Tool

**Last Updated**: February 6, 2026
**Status**: ✅ Fully Deployed and Ready to Use

---

## 🚀 In 5 Minutes

### 1. Open PowerShell
Navigate to the project folder:
```powershell
cd "C:\Users\MY PC\OneDrive\Documents\Python Scripts\legal_assistant"
```

### 2. Add Your API Keys
Create a `.env` file in the project root with:
```
ANTHROPIC_API_KEY=your_api_key_here
```

To get an API key:
- Visit [console.anthropic.com](https://console.anthropic.com)
- Create an account or log in
- Generate an API key
- Copy and paste it in `.env`

### 3. Run the Application
```powershell
& "venv\Scripts\streamlit.exe" run app.py
```

Your browser will open automatically at `http://localhost:8501`

---

## 📋 What Can This Tool Do?

### Contract Analysis
- **Upload** PDF, DOCX, or TXT files
- **Analyze** contracts instantly
- **Identify** risk areas and problematic clauses
- **Extract** key information (parties, dates, obligations)

### Risk Assessment
- Get risk scores (0-100)
- See unfavorable clauses highlighted
- Read AI-powered explanations
- Get negotiation advice

### Report Generation
- Export as PDF (professional formatted)
- Export as Word document (editable)
- Export as JSON (for integration)
- Export as Plain text (for email sharing)

### Indian Law Compliance
- Check compliance with Indian acts
- Verify consumer protection applicability
- Validate GST/tax considerations
- Ensure contract enforceability

---

## 📁 Project Files Overview

| File | Purpose |
|------|---------|
| `app.py` | Main web interface (Streamlit) |
| `config.py` | Settings and constants |
| `modules/` | Core analysis engines |
| `utils/` | Helper utilities |
| `data/` | Templates and legal references |
| `.env` | Your API keys (keep secure!) |
| `venv/` | Python dependencies |

---

## 🔧 First-Time Setup (if needed)

If Python dependencies aren't installed:

```powershell
# Navigate to project
cd "C:\Users\MY PC\OneDrive\Documents\Python Scripts\legal_assistant"

# Define Python
$python = ".\venv\Scripts\python.exe"

# Install dependencies
& $python -m pip install -r requirements-simple.txt

# Download language model
& $python -m spacy download en_core_web_sm
```

---

## 💡 Example Workflows

### Analyzing an Employment Contract
1. Click **"Analyze Contract"** tab
2. Upload your employment contract (PDF/DOCX)
3. Read the analysis and risk score
4. Click clause links to see AI explanations
5. Export as PDF for your records

### Checking a Vendor Agreement
1. Upload the vendor document
2. Check "Indian Law Compliance" section
3. Review suggested alternative clauses
4. Export word document for negotiation

### Getting Negotiation Strategy
1. Upload contract
2. Scroll to "Negotiation Strategy" section
3. Review priority areas
4. Use talking points in negotiations

---

## ⚙️ Configuration

### Change API Provider
Edit `.env`:
```
LLM_PROVIDER=anthropic  # or 'openai'
```

### Change Port (if 8501 is busy)
```powershell
& "venv\Scripts\streamlit.exe" run app.py --server.port 8502
```

### Disable Features
Edit `.env`:
```
ENABLE_AUDIT_LOGGING=False
ENABLE_GDPR_ANONYMIZATION=True
```

---

## ❓ Common Issues & Solutions

### "ModuleNotFoundError: No module named 'streamlit'"
**Fix**: Reinstall dependencies
```powershell
$python = ".\venv\Scripts\python.exe"
& $python -m pip install streamlit
```

### "ANTHROPIC_API_KEY not found"
**Fix**: Create `.env` file in project root with your API key

### Port 8501 already in use
**Fix**: Use different port
```powershell
& "venv\Scripts\streamlit.exe" run app.py --server.port 8502
```

### PowerShell won't run scripts
**Fix**: Use full Python path
```powershell
& ".\venv\Scripts\python.exe" -c "import streamlit"
```

---

## 📚 Learn More

- **Full Documentation**: See `README.md`
- **API Reference**: See `QUICK_REFERENCE.py`
- **Code Examples**: See `example_usage.py`
- **Deployment Guide**: See `DEPLOYMENT.md`
- **Project Summary**: See `PROJECT_SUMMARY.md`

---

## ✨ Key Features at a Glance

- ✅ Supports 7 contract types (Employment, Vendor, NDA, etc.)
- ✅ Extracts 12 clause categories automatically
- ✅ AI-powered plain-language explanations
- ✅ Indian law compliance checking (8+ acts)
- ✅ Multi-format document support (PDF, DOCX, TXT)
- ✅ Risk scoring with detailed analysis
- ✅ Negotiation strategy recommendations
- ✅ Export to 4 formats (PDF, Word, JSON, TXT)
- ✅ Hindi-to-Roman transliteration
- ✅ GDPR-compliant audit logging

---

## 🤝 Getting Help

If you need:
- **API Key Help**: Visit [anthropic.com](https://anthropic.com)
- **Technical Issues**: Check DEPLOYMENT.md
- **Code Questions**: Review example_usage.py
- **Feature Details**: Read README.md

---

## 🔒 Security Notes

- Keep `.env` file secure (don't share it)
- Never commit `.env` to version control
- API keys are not stored anywhere except `.env`
- Audit logs are anonymized (GDPR compliant)
- No data sent to external servers except API calls

---

## 📞 Next Steps

1. ✅ Set up API key in `.env`
2. ✅ Run `streamlit run app.py`
3. ✅ Upload a sample contract
4. ✅ Explore the analysis features
5. ✅ Try exporting a report

**Ready to analyze contracts? Let's go! 🚀**
