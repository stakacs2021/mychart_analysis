"""
Simple test script to verify the setup is working correctly
Run this after completing Step 1 to verify everything is set up properly
"""

import sys
import os

def test_python_version():
    """Test Python version"""
    print("Testing Python version...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need Python 3.8+")
        return False

def test_imports():
    """Test that required packages can be imported"""
    print("\nTesting package imports...")
    packages = [
        ('flask', 'Flask'),
        ('flask_cors', 'CORS'),
        ('flask_session', 'Session'),
        ('requests', 'requests'),
        ('dotenv', 'dotenv'),
    ]
    
    all_ok = True
    for package_name, import_name in packages:
        try:
            __import__(package_name)
            print(f"✓ {import_name} - OK")
        except ImportError:
            print(f"✗ {import_name} - NOT INSTALLED")
            print(f"  Run: pip install {package_name}")
            all_ok = False
    
    return all_ok

def test_project_structure():
    """Test that project structure is correct"""
    print("\nTesting project structure...")
    required_files = [
        'app.py',
        'requirements.txt',
        'config/epic.py',
    ]
    
    all_ok = True
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✓ {file_path} - OK")
        else:
            print(f"✗ {file_path} - MISSING")
            all_ok = False
    
    return all_ok

def test_env_file():
    """Test that .env file exists (in parent directory)"""
    print("\nTesting environment configuration...")
    env_path = os.path.join('..', '.env')
    if os.path.exists(env_path):
        print("✓ .env file exists")
        return True
    else:
        print("⚠ .env file not found (this is OK if you haven't set up Epic credentials yet)")
        print("  You'll need to create it before Step 3")
        return True  # Not a blocker for Step 1

def main():
    """Run all tests"""
    print("=" * 50)
    print("MyChart Data Export Tool - Setup Verification")
    print("=" * 50)
    
    tests = [
        ("Python Version", test_python_version),
        ("Package Imports", test_imports),
        ("Project Structure", test_project_structure),
        ("Environment File", test_env_file),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, result))
        except Exception as e:
            print(f"\n✗ Error in {name}: {e}")
            results.append((name, False))
    
    print("\n" + "=" * 50)
    print("Test Results Summary")
    print("=" * 50)
    
    all_passed = True
    for name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{name}: {status}")
        if not result:
            all_passed = False
    
    print("=" * 50)
    if all_passed:
        print("✓ All tests passed! Step 1 is complete.")
        print("\nNext steps:")
        print("1. Review Epic FHIR API documentation (Step 2)")
        print("2. Set up Epic Developer account (Step 3)")
    else:
        print("✗ Some tests failed. Please fix the issues above.")
    
    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())

