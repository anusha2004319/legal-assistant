"""
Configuration file for SME Contract Intelligence
AI-Powered Contract Analysis for Indian Businesses
"""
import os
from pathlib import Path

# Project directories
BASE_DIR = Path(__file__).parent
TEMPLATES_DIR = BASE_DIR / "templates"
DATA_DIR = BASE_DIR / "data"
AUDIT_LOGS_DIR = BASE_DIR / "audit_logs"
EXPORTS_DIR = BASE_DIR / "exports"
MODULES_DIR = BASE_DIR / "modules"
UTILS_DIR = BASE_DIR / "utils"

# Ensure directories exist
for directory in [TEMPLATES_DIR, DATA_DIR, AUDIT_LOGS_DIR, EXPORTS_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# LLM Configuration
LLM_PROVIDER = "anthropic"  # Options: "anthropic" or "openai"
LLM_MODEL = "claude-3-5-sonnet-20241022"  # Claude 3.5 Sonnet
# LLM_MODEL = "gpt-4-turbo"  # Alternative: GPT-4

# API Keys (use environment variables)
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY", "your-api-key-here")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "your-api-key-here")

# NLP Configuration
SPACY_MODEL = "en_core_web_sm"
ENABLE_MULTILINGUAL = True
SUPPORTED_LANGUAGES = ["en", "hi"]

# Contract Types
CONTRACT_TYPES = {
    "employment": "Employment Agreement",
    "vendor": "Vendor/Supplier Contract",
    "lease": "Lease Agreement",
    "partnership": "Partnership Deed",
    "service": "Service Contract",
    "nda": "Non-Disclosure Agreement",
    "ip_license": "IP License Agreement",
    "mou": "Memorandum of Understanding"
}

# Risk Level Thresholds
RISK_LEVELS = {
    "LOW": {"min": 0, "max": 33, "color": "green"},
    "MEDIUM": {"min": 34, "max": 66, "color": "orange"},
    "HIGH": {"min": 67, "max": 100, "color": "red"}
}

# Risk Factors for Scoring
RISK_FACTORS = {
    "penalty_clause": 15,
    "indemnity_clause": 12,
    "unilateral_termination": 10,
    "auto_renewal": 8,
    "non_compete": 10,
    "ip_transfer": 15,
    "jurisdiction_mismatch": 8,
    "vague_terms": 10,
    "unlimited_liability": 12,
    "broad_authority": 8
}

# Document Processing
ALLOWED_FILE_TYPES = [".pdf", ".docx", ".doc", ".txt"]
MAX_FILE_SIZE_MB = 50
PDF_EXTRACTION_METHOD = "pdfplumber"  # Options: "pdfplumber" or "PyPDF2"

# Audit & Compliance
ENABLE_AUDIT_LOGGING = True
AUDIT_LOG_RETENTION_DAYS = 90
GDPR_COMPLIANT = True

# Export Options
EXPORT_FORMATS = ["pdf", "json", "docx", "txt"]
DEFAULT_EXPORT_FORMAT = "pdf"

# Indian Law Compliance
INDIAN_LAW_ACTS = [
    "Indian Contract Act, 1872",
    "Sale of Goods Act, 1930",
    "Negotiable Instruments Act, 1881",
    "Limited Liability Partnership Act, 2008",
    "Companies Act, 2013",
    "Information Technology Act, 2000",
    "Consumer Protection Act, 2019"
]

# Knowledge Base Settings
KB_VERSION = "1.0"
KB_LAST_UPDATED = "2024-02-06"

# Streamlit Configuration
STREAMLIT_CONFIG = {
    "page_title": "Legal Assistant for SMEs",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Language Templates
LANGUAGE_TEMPLATES = {
    "en": {
        "app_title": "GenAI Legal Assistant for SMEs",
        "app_subtitle": "Understand Contracts. Identify Risks. Get Actionable Advice.",
    },
    "hi": {
        "app_title": "GenAI कानूनी सहायक SME के लिए",
        "app_subtitle": "अनुबंध समझें। जोखिम की पहचान करें। कार्रवाई योग्य सलाह प्राप्त करें।",
    }
}

# Clause Categories
CLAUSE_CATEGORIES = {
    "payment": "Payment Terms",
    "delivery": "Delivery & Performance",
    "warranty": "Warranty & Representations",
    "liability": "Liability & Indemnity",
    "termination": "Termination Conditions",
    "confidentiality": "Confidentiality & NDA",
    "intellectual_property": "Intellectual Property",
    "dispute_resolution": "Dispute Resolution",
    "force_majeure": "Force Majeure",
    "compliance": "Legal Compliance",
    "renewal": "Renewal & Extension",
    "parties": "Party Information"
}

# Clause Risk Keywords
CLAUSE_RISK_KEYWORDS = {
    "indemnify": {"risk": "HIGH", "category": "liability"},
    "unlimited": {"risk": "HIGH", "category": "liability"},
    "unilateral": {"risk": "HIGH", "category": "termination"},
    "penalty": {"risk": "MEDIUM", "category": "payment"},
    "liquidated damages": {"risk": "MEDIUM", "category": "liability"},
    "auto-renew": {"risk": "MEDIUM", "category": "renewal"},
    "non-compete": {"risk": "MEDIUM", "category": "intellectual_property"},
    "exclusive": {"risk": "MEDIUM", "category": "intellectual_property"},
    "automatic termination": {"risk": "HIGH", "category": "termination"},
    "entire agreement": {"risk": "LOW", "category": "compliance"}
}
