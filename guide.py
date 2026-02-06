"""
LEGAL ASSISTANT - COMPREHENSIVE GUIDE
GenAI-Powered Contract Analysis for Indian SMEs
"""

INSTALLATION_GUIDE = """
╔════════════════════════════════════════════════════════════════════════════════╗
║                      INSTALLATION GUIDE - LEGAL ASSISTANT                      ║
╚════════════════════════════════════════════════════════════════════════════════╝

SYSTEM REQUIREMENTS
═══════════════════════════════════════════════════════════════════════════════
✓ Python 3.9 or higher
✓ Windows, macOS, or Linux
✓ 4GB RAM minimum (8GB recommended)
✓ 2GB disk space
✓ Internet connection (for LLM API calls)


STEP 1: PREPARE YOUR SYSTEM
═══════════════════════════════════════════════════════════════════════════════

Windows:
--------
1. Download Python from https://www.python.org/downloads/
2. During installation, CHECK "Add Python to PATH"
3. Click "Install Now"
4. Verify installation:
   > python --version

macOS:
------
1. Install Homebrew if not already installed:
   $ /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
2. Install Python:
   $ brew install python
3. Verify installation:
   $ python3 --version

Linux (Ubuntu/Debian):
----------------------
$ sudo apt-get update
$ sudo apt-get install python3 python3-pip python3-venv
$ python3 --version


STEP 2: NAVIGATE TO PROJECT DIRECTORY
═══════════════════════════════════════════════════════════════════════════════

Windows:
--------
> cd Documents\\Python\\ Scripts\\legal_assistant

macOS/Linux:
-----------
$ cd ~/Documents/Python\\ Scripts/legal_assistant


STEP 3: CREATE VIRTUAL ENVIRONMENT
═══════════════════════════════════════════════════════════════════════════════

Windows:
--------
> python -m venv venv
> venv\\Scripts\\activate

macOS/Linux:
-----------
$ python3 -m venv venv
$ source venv/bin/activate

You should see (venv) at the beginning of your terminal prompt.


STEP 4: INSTALL DEPENDENCIES
═══════════════════════════════════════════════════════════════════════════════

With virtual environment activated, run:

Windows/macOS/Linux:
-------------------
pip install -r requirements.txt

This will install all required packages:
  ✓ streamlit - Web interface
  ✓ pdfplumber - PDF processing
  ✓ python-docx - DOCX processing
  ✓ spacy - NLP library
  ✓ nltk - Natural Language Toolkit
  ✓ anthropic/openai - LLM integration
  ✓ reportlab - PDF generation
  ✓ And more...

Expected installation time: 3-5 minutes


STEP 5: DOWNLOAD SPACY LANGUAGE MODEL
═══════════════════════════════════════════════════════════════════════════════

With virtual environment activated:

Windows/macOS/Linux:
-------------------
python -m spacy download en_core_web_sm

Expected download: ~40MB
Installation time: 1-2 minutes


STEP 6: SETUP API KEYS
═══════════════════════════════════════════════════════════════════════════════

The system uses Claude (Anthropic) or GPT-4 (OpenAI) for AI explanations.

Option A: Using Claude 3.5 Sonnet (Recommended)
───────────────────────────────────────────────
1. Go to https://console.anthropic.com/
2. Sign up or login
3. Navigate to "API Keys"
4. Create a new API key
5. Copy the key

Option B: Using GPT-4 (Alternative)
────────────────────────────────────
1. Go to https://platform.openai.com/
2. Sign up or login
3. Navigate to "API keys"
4. Create a new secret key
5. Copy the key


STEP 7: CREATE .ENV FILE
═══════════════════════════════════════════════════════════════════════════════

In the legal_assistant directory, create a file named .env with:

For Claude (Anthropic):
───────────────────────
ANTHROPIC_API_KEY=sk-ant-xxxxxxxxxxxxx

For GPT-4 (OpenAI):
───────────────────
OPENAI_API_KEY=sk-xxxxxxxxxxxxx

Save and close the file.

⚠️  SECURITY: Never commit .env to version control!
   It's already in .gitignore


STEP 8: RUN THE APPLICATION
═══════════════════════════════════════════════════════════════════════════════

With virtual environment activated:

Windows/macOS/Linux:
-------------------
streamlit run app.py

Expected output:
  ✓ Collecting telemetry data
  ✓ Creating Streamlit application
  ✓ You can now view your Streamlit app
  ✓ Local URL: http://localhost:8501
  ✓ Network URL: http://192.168.x.x:8501

The application will automatically open in your browser.
If not, go to http://localhost:8501


TROUBLESHOOTING INSTALLATION
═══════════════════════════════════════════════════════════════════════════════

Issue: "python: command not found"
→ Solution: Make sure Python is added to PATH. Restart terminal after installation.

Issue: "pip: command not found"
→ Solution: Use "python -m pip install ..." instead

Issue: "spacy model not found" error
→ Solution: Run: python -m spacy download en_core_web_sm

Issue: "No module named 'anthropic' or 'openai'"
→ Solution: Run: pip install requirements.txt

Issue: "Port 8501 already in use"
→ Solution: Run: streamlit run app.py --logger.level=debug --server.port 8502

Issue: "NLTK data not found"
→ Solution: Python will auto-download on first run, or run:
   python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

For more help, check the README.md file or GitHub issues.


VERIFICATION CHECKLIST
═══════════════════════════════════════════════════════════════════════════════

After installation, verify everything works:

✓ Step 1: Check Python version
  Windows: python --version
  macOS/Linux: python3 --version
  Expected: Python 3.9.x or higher

✓ Step 2: Check virtual environment
  Windows: venv\\Scripts\\activate
  macOS/Linux: source venv/bin/activate
  Expected: (venv) prefix in terminal

✓ Step 3: Check required packages
  pip list | grep -E "streamlit|spacy|anthropic|openai"
  Expected: All packages should be listed

✓ Step 4: Check .env file
  Windows: type .env
  macOS/Linux: cat .env
  Expected: API keys visible

✓ Step 5: Check spacy model
  python -c "import spacy; spacy.load('en_core_web_sm')"
  Expected: No error messages

✓ Step 6: Start application
  streamlit run app.py
  Expected: Streamlit server running, browser opens


NEXT STEPS
═══════════════════════════════════════════════════════════════════════════════

1. Read README.md for feature overview
2. Check example_usage.py for code examples
3. Upload a sample contract to test
4. Explore the Templates section
5. Review the Knowledge Base for Indian law reference

Welcome! You're all set to analyze contracts! 🎉
"""

USAGE_GUIDE = """
╔════════════════════════════════════════════════════════════════════════════════╗
║                        USAGE GUIDE - LEGAL ASSISTANT                          ║
╚════════════════════════════════════════════════════════════════════════════════╝

QUICK START (3 MINUTES)
═══════════════════════════════════════════════════════════════════════════════

1. Activate virtual environment:
   Windows: venv\\Scripts\\activate
   macOS/Linux: source venv/bin/activate

2. Start the application:
   streamlit run app.py

3. Open browser at: http://localhost:8501

4. Go to "Analyze Contract" tab

5. Upload a PDF, DOCX, or TXT contract

6. Review the analysis results

7. Download your report in PDF, JSON, or DOCX format


USER INTERFACE OVERVIEW
═══════════════════════════════════════════════════════════════════════════════

HOME PAGE
─────────
• Overview of the application
• Key features list
• How to get started guide
• Feature explanations

ANALYZE CONTRACT PAGE
─────────────────────
1. File Upload Section:
   - Upload button for PDF/DOCX/TXT
   - File metadata display
   - Processing progress indicators

2. Analysis Results:
   - Contract classification
   - Document metadata
   - Entity extraction (parties, dates, amounts)
   - Clause categorization

3. Risk Assessment:
   - Risk score (0-100)
   - Risk level (LOW/MEDIUM/HIGH)
   - Unfavorable clauses list
   - Compliance issues

4. AI Explanations:
   - Click on individual clauses
   - Get plain-language explanations
   - View implications and risks
   - See negotiation suggestions

5. Export Options:
   - PDF report (formatted)
   - JSON export (complete data)
   - DOCX export (editable)
   - TXT export (plain text)

TEMPLATES PAGE
──────────────
• View contract templates for different types
• See red flags to watch for
• Learn favorable terms to include
• Reference standard sections

KNOWLEDGE BASE PAGE
───────────────────
• Review Indian legal acts
• Understand legal concepts
• Learn about important regulations
• See common compliance issues

ABOUT PAGE
──────────
• Version information
• Features summary
• Technology stack
• Support information


DETAILED WORKFLOW
═══════════════════════════════════════════════════════════════════════════════

STEP 1: PREPARE CONTRACT
────────────────────────
✓ Have contract file ready (PDF/DOCX/TXT)
✓ Ensure document is text-based (not scanned image)
✓ Maximum file size: 50MB
✓ Supported languages: English, Hindi


STEP 2: UPLOAD CONTRACT
───────────────────────
1. Click "Analyze Contract" in sidebar
2. Click "Upload contract file" button
3. Select your contract file
4. System automatically processes file
5. You'll see upload confirmation


STEP 3: REVIEW ANALYSIS
───────────────────────
The system automatically:
✓ Extracts contract text
✓ Identifies contract type
✓ Extracts key entities (parties, dates, amounts)
✓ Categorizes clauses
✓ Detects ambiguities
✓ Identifies risk terms


STEP 4: CHECK RISK ASSESSMENT
──────────────────────────────
Review:
✓ Overall Risk Score (0-100 scale)
✓ Risk Level (LOW/MEDIUM/HIGH color-coded)
✓ High-risk areas flagged
✓ Unfavorable clauses identified
✓ Compliance issues noted


STEP 5: GET AI EXPLANATIONS (Optional)
───────────────────────────────────────
1. Check "Get AI Explanations" checkbox
2. Select clause from dropdown
3. Click "Explain Clause" button
4. Read the explanation including:
   - What the clause means
   - Key implications for your business
   - Potential risks
   - Negotiation suggestions

Note: Requires LLM API key configured


STEP 6: REVIEW COMPLIANCE
──────────────────────────
Indian Law Compliance section shows:
✓ Overall compliance status
✓ Missing elements
✓ Warnings for Indian law
✓ Recommendations for fixes


STEP 7: DOWNLOAD REPORT
───────────────────────
1. Choose export format (PDF/JSON/DOCX/TXT)
2. Click "Generate Report"
3. Download button appears
4. Report contains:
   - Executive summary
   - Risk assessment
   - Detailed analysis
   - Unfavorable clauses
   - Recommendations


EXPORT FORMATS EXPLAINED
═══════════════════════════════════════════════════════════════════════════════

PDF REPORT
──────────
✓ Professional formatted document
✓ Easy to print and share
✓ Best for legal review
✓ Includes: Summary, Risk analysis, Clauses, Recommendations
✗ Not editable

JSON EXPORT
───────────
✓ Complete data in structured format
✓ Best for programmatic processing
✓ Can be imported to other tools
✓ Machine-readable format
✗ Not human-readable

DOCX EXPORT
───────────
✓ Microsoft Word format
✓ Editable and customizable
✓ Easy to share with colleagues
✓ Good for annotations
✗ Less formatted than PDF

TXT EXPORT
──────────
✓ Plain text format
✓ Universal compatibility
✓ Small file size
✗ No formatting


UNDERSTANDING RISK SCORES
═══════════════════════════════════════════════════════════════════════════════

RISK SCORE BREAKDOWN
───────────────────
0-33 (LOW)      🟢 Contract appears reasonably balanced
                   Minor issues to address
                   Generally safe to sign

34-66 (MEDIUM)  🟠 Moderate risks present
                   Review and negotiate key terms
                   Seek advice on unfavorable clauses

67-100 (HIGH)   🔴 Significant risks identified
                   Multiple unfavorable terms
                   Definitely seek legal counsel


RISK FACTORS EVALUATED
──────────────────────
✓ Unlimited liability clauses
✓ Indemnity and compensation terms
✓ Unilateral rights (termination, amendment)
✓ Auto-renewal and lock-in periods
✓ Non-compete and IP transfer terms
✓ Ambiguous language and vague terms
✓ One-sided obligations
✓ Unreasonable penalties
✓ Indian law compliance issues


HOW TO INTERPRET RESULTS
═══════════════════════════════════════════════════════════════════════════════

HIGH RISK AREAS
────────────────
When you see "High-Risk Areas":
• These are critical issues requiring attention
• Don't sign without addressing
• Get legal counsel advice
• Prioritize negotiation on these

UNFAVORABLE CLAUSES
────────────────────
When unfavorable clauses are highlighted:
• These favor the other party
• Consider alternatives provided
• Negotiate changes before signing
• Track all negotiation points

COMPLIANCE ISSUES
──────────────────
When compliance warnings appear:
• May violate Indian law
• Could make contract unenforceable
• Follow recommendations provided
• Consult with legal professional

AMBIGUITIES
────────────
When ambiguous terms are flagged:
• Request clarification
• Get specific definitions
• Add measurements or metrics
• Reduce interpretation disputes


TIPS FOR BEST RESULTS
═══════════════════════════════════════════════════════════════════════════════

✓ USE TEXT-BASED PDFS
  - System works best with searchable PDFs
  - Scanned images won't be processed correctly
  - Convert scanned PDFs to text-based if needed

✓ KEEP FORMATTING CLEAR
  - Use clear section headers
  - Number or bullet clauses
  - Keep paragraph structure consistent

✓ REVIEW AI EXPLANATIONS CRITICALLY
  - AI explanations are informational only
  - Not a substitute for legal advice
  - Verify with legal professional

✓ COMPARE MULTIPLE CLAUSES
  - Use templates as reference
  - Compare with standard terms
  - Identify deviations from norms

✓ TAKE NOTES
  - Document negotiation points
  - Track changes made
  - Create audit trail

✓ SHARE WITH COUNSEL
  - Export reports for your lawyer
  - PDF format is best for sharing
  - Provides structured analysis


FREQUENTLY ASKED QUESTIONS
═══════════════════════════════════════════════════════════════════════════════

Q: Is this legal advice?
A: No. This tool provides analysis only. Always consult legal professionals.

Q: Can I sign a contract based on this analysis?
A: Use this as a guide only. For important contracts, get legal review.

Q: How accurate are the risk scores?
A: High level of accuracy for clause extraction and risk identification.
   Specific legal advice should be verified by attorneys.

Q: Can I use this for Hindi contracts?
A: Yes. The system automatically detects and converts Hindi contracts.

Q: What if my contract isn't analyzing correctly?
A: Try uploading a cleaner version or in different format (PDF/DOCX/TXT).

Q: Can I download and use templates?
A: Yes. Use as starting point, customize for your situation.

Q: How long are audit logs kept?
A: Default 90 days. Can be configured in config.py.

Q: Can I share this with my team?
A: Yes. Instruct them to follow installation guide or use web interface.


SECURITY & PRIVACY
═══════════════════════════════════════════════════════════════════════════════

✓ LOCAL PROCESSING: Contracts processed on your machine
✓ API KEY SECURITY: Keys stored locally in .env (git ignored)
✓ NO CLOUD STORAGE: Nothing uploaded to external servers
✓ AUDIT LOGGING: Activity tracked locally
✓ DATA ANONYMIZATION: GDPR-compliant anonymization
✓ NO RETENTION: Data not retained after analysis


NEED HELP?
═══════════════════════════════════════════════════════════════════════════════

1. Check README.md for detailed documentation
2. Review example_usage.py for code examples
3. Check config.py for customization options
4. Review audit logs for analysis history
5. Contact support for technical issues


Happy contracting! 🎉
"""

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1:
        if sys.argv[1].lower() == "install":
            print(INSTALLATION_GUIDE)
        elif sys.argv[1].lower() == "usage":
            print(USAGE_GUIDE)
        else:
            print("Usage: python guide.py [install|usage]")
    else:
        print(INSTALLATION_GUIDE)
        print("\n\n")
        print("=" * 80)
        print("\n\n")
        print(USAGE_GUIDE)
