"""
Test script to verify the FAQ Chatbot setup
Run this after setting up your .env file
"""

import sys
import os

def check_python_version():
    """Check if Python version is compatible"""
    print("Checking Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need Python 3.8+")
        return False

def check_env_file():
    """Check if .env file exists and has API key"""
    print("\nChecking .env file...")
    if not os.path.exists('.env'):
        print("✗ .env file not found")
        print("  → Copy .env.example to .env and add your Groq API key")
        return False
    
    with open('.env', 'r') as f:
        content = f.read()
        if 'GROQ_API_KEY' in content and 'gsk_' in content:
            if 'your_groq_api_key_here' not in content:
                print("✓ .env file exists with API key")
                return True
            else:
                print("✗ .env file exists but API key not configured")
                print("  → Add your actual Groq API key to .env")
                return False
        else:
            print("✗ .env file missing GROQ_API_KEY")
            return False

def check_imports():
    """Check if required packages are installed"""
    print("\nChecking required packages...")
    packages = {
        'fastapi': 'FastAPI',
        'uvicorn': 'Uvicorn',
        'streamlit': 'Streamlit',
        'langchain': 'LangChain',
        'langchain_groq': 'LangChain Groq',
        'langchain_community': 'LangChain Community',
        'pypdf': 'PyPDF',
    }
    
    all_ok = True
    for module, name in packages.items():
        try:
            __import__(module)
            print(f"✓ {name}")
        except ImportError:
            print(f"✗ {name} not installed")
            all_ok = False
    
    if not all_ok:
        print("\n  → Run: pip install -r requirements.txt")
    
    return all_ok

def check_directories():
    """Check if required directories exist"""
    print("\nChecking directory structure...")
    dirs = ['backend', 'frontend', 'uploads']
    
    all_ok = True
    for directory in dirs:
        if os.path.exists(directory):
            print(f"✓ {directory}/")
        else:
            print(f"✗ {directory}/ not found")
            all_ok = False
    
    return all_ok

def check_files():
    """Check if required files exist"""
    print("\nChecking required files...")
    files = {
        'backend/pdf_loader.py': 'PDF Loader',
        'backend/qa_chain.py': 'QA Chain',
        'backend/main.py': 'Backend Server',
        'frontend/app.py': 'Frontend UI',
        'requirements.txt': 'Requirements',
    }
    
    all_ok = True
    for filepath, name in files.items():
        if os.path.exists(filepath):
            print(f"✓ {name}")
        else:
            print(f"✗ {name} not found")
            all_ok = False
    
    return all_ok

def main():
    print("=" * 50)
    print("FAQ Chatbot - Setup Verification")
    print("=" * 50)
    
    results = []
    
    results.append(check_python_version())
    results.append(check_directories())
    results.append(check_files())
    results.append(check_imports())
    results.append(check_env_file())
    
    print("\n" + "=" * 50)
    if all(results):
        print("✓ All checks passed! You're ready to go!")
        print("=" * 50)
        print("\nNext steps:")
        print("1. Get FREE Groq API key: https://console.groq.com/keys")
        print("2. Add your Groq API key to .env")
        print("3. Run: start.bat (or start.ps1 in PowerShell)")
        print("3. Or manually:")
        print("   - Terminal 1: cd backend && python main.py")
        print("   - Terminal 2: cd frontend && streamlit run app.py")
    else:
        print("✗ Some checks failed. Please fix the issues above.")
        print("=" * 50)
    
    print()

if __name__ == "__main__":
    main()
