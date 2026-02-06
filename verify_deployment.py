#!/usr/bin/env python3
"""
Verification script to check if the Legal Assistant is properly deployed
"""

import os
import sys
from pathlib import Path

def check_file_exists(filepath, description):
    """Check if a file exists"""
    if Path(filepath).exists():
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description}: {filepath} NOT FOUND")
        return False

def check_module_importable(module_name):
    """Check if a Python module can be imported"""
    try:
        __import__(module_name)
        print(f"✅ Module '{module_name}' is importable")
        return True
    except ImportError as e:
        print(f"❌ Module '{module_name}' import failed: {e}")
        return False

def main():
    """Main verification function"""
    print("=" * 60)
    print("Legal Assistant Deployment Verification")
    print("=" * 60)
    print()
    
    # Get project root
    project_root = Path(__file__).parent
    os.chdir(project_root)
    
    print(f"Project Root: {project_root}")
    print()
    
    # Check core files
    print("Checking Core Files...")
    print("-" * 60)
    files_ok = True
    files_ok &= check_file_exists("app.py", "Main Application")
    files_ok &= check_file_exists("config.py", "Configuration")
    files_ok &= check_file_exists("modules/__init__.py", "Modules Package")
    files_ok &= check_file_exists("utils/__init__.py", "Utils Package")
    files_ok &= check_file_exists("data/templates.json", "Contract Templates")
    files_ok &= check_file_exists("data/indian_law_references.json", "Legal References")
    print()
    
    # Check environment
    print("Checking Environment...")
    print("-" * 60)
    env_ok = True
    env_ok &= check_file_exists(".env.example", "Environment Example")
    if Path(".env").exists():
        print("✅ .env file exists")
    else:
        print("⚠️  .env file not found (needed for API keys)")
        env_ok = False
    print()
    
    # Check Python modules
    print("Checking Python Modules...")
    print("-" * 60)
    modules_ok = True
    modules_ok &= check_module_importable("streamlit")
    modules_ok &= check_module_importable("spacy")
    modules_ok &= check_module_importable("nltk")
    modules_ok &= check_module_importable("pdfplumber")
    modules_ok &= check_module_importable("docx")
    modules_ok &= check_module_importable("anthropic")
    print()
    
    # Check data files
    print("Checking Data Files...")
    print("-" * 60)
    import json
    data_ok = True
    
    try:
        with open("data/templates.json") as f:
            templates = json.load(f)
        print(f"✅ Templates file valid ({len(templates)} types)")
        data_ok &= True
    except Exception as e:
        print(f"❌ Templates file error: {e}")
        data_ok = False
    
    try:
        with open("data/indian_law_references.json") as f:
            laws = json.load(f)
        print(f"✅ Legal references file valid ({len(laws)} laws)")
        data_ok &= True
    except Exception as e:
        print(f"❌ Legal references error: {e}")
        data_ok = False
    print()
    
    # Check directories
    print("Checking Directory Structure...")
    print("-" * 60)
    dirs_ok = True
    for dirname in ["modules", "utils", "data", "venv", "audit_logs", "exports"]:
        if Path(dirname).exists():
            print(f"✅ Directory '{dirname}' exists")
            dirs_ok &= True
        else:
            print(f"⚠️  Directory '{dirname}' not found (will be created on first run)")
    print()
    
    # Summary
    print("=" * 60)
    print("Verification Summary")
    print("=" * 60)
    all_ok = files_ok and env_ok and modules_ok and data_ok and dirs_ok
    
    if all_ok:
        print("✅ All checks passed! Application is ready to run.")
        print()
        print("Next steps:")
        print("1. Add your ANTHROPIC_API_KEY to .env file")
        print("2. Run: streamlit run app.py")
        print("3. Open browser to http://localhost:8501")
        return 0
    else:
        print("⚠️  Some checks failed. Please review above.")
        print()
        if not env_ok:
            print("Action Required:")
            print("- Create .env file from .env.example")
            print("- Add your API keys")
        if not modules_ok:
            print("Action Required:")
            print("- Run: pip install -r requirements-simple.txt")
            print("- Run: python -m spacy download en_core_web_sm")
        return 1

if __name__ == "__main__":
    sys.exit(main())
