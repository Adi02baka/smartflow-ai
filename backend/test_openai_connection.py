#!/usr/bin/env python3
"""
Test OpenAI API connection
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

print("=" * 60)
print("OpenAI API Connection Test")
print("=" * 60)
print()

if not OPENAI_API_KEY:
    print("[ERROR] OPENAI_API_KEY not found in .env file")
    print()
    print("Please add to backend/.env:")
    print("OPENAI_API_KEY=your_api_key_here")
    exit(1)

print(f"[OK] OPENAI_API_KEY found: {OPENAI_API_KEY[:10]}...{OPENAI_API_KEY[-4:]}")
print()

try:
    from openai import OpenAI
    client = OpenAI(api_key=OPENAI_API_KEY)
    
    # Test with a simple request
    print("Testing OpenAI API connection...")
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "Say 'Connection successful' if you can read this."}
        ],
        max_tokens=10
    )
    
    result = response.choices[0].message.content
    print(f"[SUCCESS] OpenAI API is working!")
    print(f"Response: {result}")
    print()
    print("Your LLM arrangement endpoint is ready to use!")
    
except ImportError:
    print("[ERROR] OpenAI package not installed")
    print("Run: pip install openai")
except Exception as e:
    print(f"[ERROR] OpenAI API test failed: {e}")
    print()
    print("Please check:")
    print("1. Your API key is correct")
    print("2. You have credits in your OpenAI account")
    print("3. Your internet connection is working")

print()

