#!/usr/bin/env python3
"""
Quick test - just checks if API key loads from .env
Run: python quick_test.py
"""

import os

# Try to load .env
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

api_key = os.getenv("OPENAI_API_KEY", "")

if api_key:
    print("✅ API key loaded successfully!")
    print(f"   Key: {api_key[:7]}...{api_key[-4:] if len(api_key) > 11 else '****'}")
    print(f"   Length: {len(api_key)} characters")
    
    if api_key.startswith("sk-"):
        print("   Format: ✅ Correct (starts with 'sk-')")
    else:
        print("   Format: ⚠️  Warning (doesn't start with 'sk-')")
else:
    print("❌ API key not found!")
    print("\n💡 Make sure your .env file contains:")
    print("   OPENAI_API_KEY=sk-your-actual-key-here")
    print("\n💡 And that it's in the same directory as this script.")

