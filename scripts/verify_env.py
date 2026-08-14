"""
TruthLens AI - Environment Verification Script (Phase 2)
Verifies that all required Python dependencies are successfully installed in the virtual environment.
"""

import sys

def verify_packages():
    required_packages = [
        ("FastAPI", "fastapi"),
        ("Uvicorn", "uvicorn"),
        ("Scikit-Learn", "sklearn"),
        ("Pandas", "pandas"),
        ("NumPy", "numpy"),
        ("NLTK", "nltk"),
        ("BeautifulSoup4", "bs4"),
        ("TLDExtract", "tldextract"),
        ("Pydantic", "pydantic"),
        ("Python-Dotenv", "dotenv")
    ]

    print("=" * 60)
    print("TruthLens AI - Python Virtual Environment Verification")
    print(f"Python Executable: {sys.executable}")
    print(f"Python Version:    {sys.version.split()[0]}")
    print("=" * 60)

    all_passed = True
    for name, module_name in required_packages:
        try:
            mod = __import__(module_name)
            version = getattr(mod, "__version__", "Available")
            print(f"  [OK] {name:<20} : {version}")
        except ImportError as e:
            print(f"  [FAIL] {name:<20} : FAILED ({e})")
            all_passed = False

    print("=" * 60)
    if all_passed:
        print("SUCCESS: All required Phase 2 dependencies are installed and available!")
    else:
        print("ERROR: Some dependencies are missing. Please re-run pip install.")
    print("=" * 60)

if __name__ == "__main__":
    verify_packages()
