#!/usr/bin/env python3
"""
Test script to verify your OpenAI API key is correctly set in .env file
"""

import os
import sys

def test_env_file():
    """Test if .env file exists and is readable"""
    print("🔍 Testing .env file...")
    
    if not os.path.exists(".env"):
        print("❌ .env file not found!")
        print("💡 Create a .env file with: OPENAI_API_KEY=sk-your-key-here")
        return False
    
    print("✅ .env file exists")
    return True

def test_dotenv_loading():
    """Test if python-dotenv can load the .env file"""
    print("\n🔍 Testing python-dotenv...")
    
    try:
        from dotenv import load_dotenv
        print("✅ python-dotenv is installed")
        
        # Load .env file
        result = load_dotenv()
        if result:
            print("✅ .env file loaded successfully")
        else:
            print("⚠️  .env file not found or empty (but dotenv works)")
        return True
    except ImportError:
        print("⚠️  python-dotenv not installed")
        print("💡 Install it with: pip install python-dotenv")
        print("   Or use: pip install -r requirements.txt")
        print("\n   Note: You can still use system environment variables without python-dotenv")
        return False  # This is a warning, not a critical failure

def test_api_key_presence():
    """Test if API key is present in environment"""
    print("\n🔍 Testing API key presence...")
    
    api_key = os.getenv("OPENAI_API_KEY", "")
    
    if not api_key:
        print("❌ OPENAI_API_KEY not found in environment")
        print("💡 Make sure your .env file contains: OPENAI_API_KEY=sk-your-key-here")
        return False
    
    print(f"✅ API key found: {api_key[:7]}...{api_key[-4:] if len(api_key) > 11 else '****'}")
    return True

def test_api_key_format():
    """Test if API key has correct format"""
    print("\n🔍 Testing API key format...")
    
    api_key = os.getenv("OPENAI_API_KEY", "")
    
    if not api_key.startswith("sk-"):
        print("⚠️  Warning: API key doesn't start with 'sk-'")
        print("   This might be incorrect, but will still try to use it")
        return True  # Not a hard failure, just a warning
    
    print("✅ API key format looks correct (starts with 'sk-')")
    return True

def test_api_key_length():
    """Test if API key has reasonable length"""
    print("\n🔍 Testing API key length...")
    
    api_key = os.getenv("OPENAI_API_KEY", "")
    
    if len(api_key) < 20:
        print("⚠️  Warning: API key seems too short")
        return False
    
    if len(api_key) > 100:
        print("⚠️  Warning: API key seems too long")
        return False
    
    print(f"✅ API key length looks reasonable ({len(api_key)} characters)")
    return True

def test_api_connection():
    """Test actual API connection (optional)"""
    print("\n🔍 Testing API connection...")
    
    api_key = os.getenv("OPENAI_API_KEY", "")
    
    if not api_key:
        print("❌ Cannot test connection - no API key found")
        return False
    
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        
        # Make a minimal API call to test
        print("   Making test API call...")
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[{"role": "user", "content": "Say 'test'"}],
            max_tokens=5
        )
        
        print("✅ API connection successful!")
        print(f"   Response: {response.choices[0].message.content.strip()}")
        return True
        
    except Exception as e:
        print(f"❌ API connection failed: {str(e)}")
        print("💡 Check if your API key is valid and has credits")
        return False

def main():
    """Run all tests"""
    print("=" * 60)
    print("🔐 OpenAI API Key Test Script")
    print("=" * 60)
    
    results = []
    
    # Test 1: .env file exists
    results.append(("Environment file", test_env_file()))
    
    # Test 2: dotenv loading
    dotenv_ok = test_dotenv_loading()
    results.append(("Dotenv loading", dotenv_ok))
    
    # Try to load .env manually if dotenv is available
    if dotenv_ok:
        try:
            from dotenv import load_dotenv
            load_dotenv()
        except:
            pass
    
    # Continue testing - check both .env and system environment
    api_key_from_env = os.getenv("OPENAI_API_KEY", "")
    if api_key_from_env or dotenv_ok:
        # Test 3: API key presence
        results.append(("API key presence", test_api_key_presence()))
        
        # Test 4: API key format
        results.append(("API key format", test_api_key_format()))
        
        # Test 5: API key length
        results.append(("API key length", test_api_key_length()))
        
        # Test 6: API connection (optional - asks user)
        print("\n" + "=" * 60)
        test_connection = input("Test actual API connection? (y/n): ").lower().strip()
        if test_connection == 'y':
            results.append(("API connection", test_api_connection()))
        else:
            print("⏭️  Skipping API connection test")
            results.append(("API connection", None))
    
    # Summary
    print("\n" + "=" * 60)
    print("📊 Test Summary")
    print("=" * 60)
    
    for test_name, result in results:
        if result is None:
            status = "⏭️  Skipped"
        elif result:
            status = "✅ Passed"
        else:
            status = "❌ Failed"
        print(f"{status} - {test_name}")
    
    # Final verdict
    # Don't count dotenv as critical - it's optional if using system env vars
    critical_results = [(name, r) for name, r in results if name != "Dotenv loading" and r is not None]
    passed = sum(1 for _, r in critical_results if r is True)
    total = len(critical_results)
    
    print("\n" + "=" * 60)
    if passed == total and total > 0:
        print("🎉 All critical tests passed! Your API key is configured correctly.")
        if not dotenv_ok:
            print("\n💡 Tip: Install python-dotenv for .env file support:")
            print("   pip install python-dotenv")
        return 0
    elif passed > 0:
        print(f"⚠️  {passed}/{total} critical tests passed. Please fix the issues above.")
        return 1
    else:
        print("❌ Tests failed. Please check your .env file configuration.")
        print("\n💡 Quick fix:")
        print("   1. Install python-dotenv: pip install python-dotenv")
        print("   2. Create .env file with: OPENAI_API_KEY=sk-your-key-here")
        return 1

if __name__ == "__main__":
    sys.exit(main())

