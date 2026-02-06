# SME Contract Intelligence - Setup Guide

## Overview
SME Contract Intelligence is an AI-powered contract analysis platform designed for Indian businesses. It helps small and medium business owners understand complex contracts, identify risks, and receive actionable advice in plain language.

## Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Step 1: Clone/Download Repository
```bash
cd legal_assistant
```

### Step 2: Create Virtual Environment (Recommended)
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Download spaCy Model
```bash
python -m spacy download en_core_web_sm
```

### Step 5: Set Up Environment Variables
Create a `.env` file in the project root:
```
ANTHROPIC_API_KEY=your_anthropic_api_key
OPENAI_API_KEY=your_openai_api_key
```

If using Anthropic Claude:
- Get API key from: https://console.anthropic.com/

If using OpenAI GPT-4:
- Get API key from: https://platform.openai.com/api-keys

### Step 6: Run Application
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Configuration

Edit `config.py` to customize:
- LLM provider (Anthropic/OpenAI)
- NLP model settings
- Risk scoring thresholds
- Supported contract types
- Export formats

## Project Structure

```
legal_assistant/
├── app.py                          # Main Streamlit application
├── config.py                       # Configuration settings
├── requirements.txt                # Python dependencies
├── README.md                       # This file
│
├── modules/
│   ├── contract_analyzer.py       # NLP contract analysis
│   ├── risk_assessment.py         # Risk scoring & assessment
│   ├── llm_explainer.py           # LLM integration for explanations
│   └── report_generator.py        # Report generation (PDF/JSON/DOCX)
│
├── utils/
│   ├── document_processor.py      # PDF/DOCX/TXT processing
│   ├── text_normalizer.py         # Text normalization & multilingual support
│   └── logger.py                  # Audit logging
│
├── templates/
│   └── templates.json             # Contract templates & red flags
│
├── data/
│   └── indian_law_references.json # Indian legal framework reference
│
├── audit_logs/                    # Audit trail logs (auto-created)
├── exports/                       # Generated reports (auto-created)
└── .gitignore                     # Git ignore rules
```

## Usage Guide

### 1. Upload Contract
- Go to "Analyze Contract" page
- Upload PDF, DOCX, or TXT file
- System automatically extracts and analyzes content

### 2. View Analysis
- **Contract Classification**: Automatic type detection
- **Entity Extraction**: Parties, dates, amounts, jurisdiction
- **Clause Analysis**: Categorized and extracted clauses
- **Risk Assessment**: Comprehensive risk scoring

### 3. Get Insights
- **AI Explanations**: Click on clauses for plain-language explanations
- **Compliance Check**: Indian law compliance review
- **Unfavorable Terms**: Highlighted problematic clauses
- **Recommendations**: Actionable negotiation strategies

### 4. Export Report
Choose from:
- **PDF**: Professional PDF report with formatting
- **JSON**: Complete analysis in JSON format
- **DOCX**: Word document for sharing
- **TXT**: Plain text format

## Key Features

### Contract Analysis
- ✅ Contract type classification
- ✅ Clause extraction and categorization  
- ✅ Named entity recognition (parties, dates, amounts)
- ✅ Obligation/Right/Prohibition identification
- ✅ Ambiguity detection

### Risk Assessment
- ✅ Clause-level risk scores
- ✅ Contract-level composite risk score
- ✅ Identification of 10+ risk factors
- ✅ Unfavorable clause highlighting
- ✅ Alternative clause suggestions

### Legal Insights
- ✅ Plain-language explanations (AI-powered)
- ✅ Indian law compliance checking
- ✅ Negotiation strategy suggestions
- ✅ Standardized contract templates
- ✅ Knowledge base of Indian statutes

### Compliance & Security
- ✅ Audit trail logging
- ✅ GDPR-compliant anonymization
- ✅ Local processing (privacy-first)
- ✅ No data storage on external servers

## Supported Contract Types

1. **Employment Agreements** - Salary, benefits, termination terms
2. **Vendor/Supplier Contracts** - Delivery, payment, quality
3. **Lease Agreements** - Rental terms, maintenance, deposits
4. **Partnership Deeds** - Capital, profit sharing, dissolution
5. **Service Contracts** - Scope, performance, liabilities
6. **NDAs** - Confidentiality, disclosure obligations
7. **IP Licenses** - Rights, royalties, restrictions

## Risk Assessment Methodology

### Risk Scoring
- **0-33**: LOW RISK (Green) - Contract is reasonably balanced
- **34-66**: MEDIUM RISK (Orange) - Review and negotiate key terms
- **67-100**: HIGH RISK (Red) - Seek legal counsel before signing

### Risk Factors
- Unlimited liability clauses (15 points)
- Indemnity clauses (12 points)
- Unilateral termination (10 points)
- Auto-renewal clauses (8 points)
- Non-compete clauses (10 points)
- IP transfer terms (15 points)
- Ambiguous language (10 points)
- And more...

## API Integration

### Using Claude 3.5 Sonnet (Recommended)
```python
from modules.llm_explainer import LLMExplainer

explainer = LLMExplainer()
explanation = explainer.explain_clause(
    clause_text="Example clause text...",
    clause_category="liability"
)
```

### Using GPT-4
Update `config.py`:
```python
LLM_PROVIDER = "openai"
LLM_MODEL = "gpt-4-turbo"
```

## Indian Law Compliance

The system checks compliance with:
- Indian Contract Act, 1872
- Sale of Goods Act, 1930
- Negotiable Instruments Act, 1881
- Limited Liability Partnership Act, 2008
- Companies Act, 2013
- Information Technology Act, 2000
- Consumer Protection Act, 2019
- Arbitration and Conciliation Act, 1996

## Troubleshooting

### Issue: "spaCy model not found"
```bash
python -m spacy download en_core_web_sm
```

### Issue: "Could not connect to LLM"
- Verify API keys in `.env` file
- Check API key validity
- Ensure internet connection

### Issue: "PDF extraction failed"
- Ensure PDF is text-based (not scanned image)
- Try converting PDF to another format

### Issue: "Streamlit not found"
```bash
pip install streamlit
```

## Advanced Configuration

### Custom Risk Factors
Edit `config.py` > `RISK_FACTORS` dict:
```python
RISK_FACTORS = {
    "penalty_clause": 15,
    "indemnity_clause": 12,
    # Add custom factors...
}
```

### Add New Clause Categories
Edit `config.py` > `CLAUSE_CATEGORIES`:
```python
CLAUSE_CATEGORIES = {
    "payment": "Payment Terms",
    # Add new categories...
}
```

## Performance Tips

1. **For Large Contracts**: System handles up to 50MB files
   - Break very large contracts into parts if needed

2. **For Better Accuracy**: 
   - Use text-based PDFs (not scanned images)
   - Format contracts clearly with section headers

3. **For Faster Processing**:
   - Process during off-peak hours
   - Use local API keys for faster response

## Security & Privacy

- ✅ All processing done locally or with your API keys
- ✅ No data sent to third parties
- ✅ Audit logs stored locally with anonymization
- ✅ Support for GDPR compliance
- ✅ No long-term data retention

## Limitations

- Does not provide legal advice (for information only)
- Does not replace qualified legal counsel
- Cannot access case law or live legal databases
- Multilingual support limited to English/Hindi
- Accuracy depends on contract clarity

## Support & Contribution

For issues, feature requests, or contributions:
1. Check existing issues
2. Provide clear description
3. Include sample contract (if possible)
4. Note Python version and OS

## License

This project is provided for educational and business purposes.

## Disclaimer

**IMPORTANT**: This tool provides information analysis only and does NOT constitute legal advice. 
Always consult with qualified legal counsel before signing contracts. Users are responsible for 
all decisions based on this tool's output.

## Version History

### v1.0 (February 2026)
- Initial release
- Support for 7 contract types
- Risk assessment system
- PDF/DOCX/TXT export
- Indian law compliance checking
- Audit logging
- AI-powered explanations

---

**Last Updated**: February 2026  
**Developed For**: Indian SMEs  
**Status**: Production Ready
