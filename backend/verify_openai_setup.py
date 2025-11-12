#!/usr/bin/env python3
"""
Verify OpenAI API key setup
"""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file
env_path = Path(__file__).parent / '.env'
load_dotenv(env_path)

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')

print("=" * 60)
print("OpenAI API Key Verification")
print("=" * 60)
print()

if not OPENAI_API_KEY:
    print("[ERROR] OPENAI_API_KEY not found in backend/.env")
    print()
    print("Solution:")
    print("1. Open backend/.env file")
    print("2. Add this line:")
    print("   OPENAI_API_KEY=sk-your-actual-api-key")
    print("3. Replace 'sk-your-actual-api-key' with your real OpenAI API key")
    print("4. Save the file and restart the backend server")
    exit(1)

if OPENAI_API_KEY == 'your_openai_api_key_here':
    print("[WARNING] OPENAI_API_KEY is still set to placeholder value")
    print()
    print("Current value: OPENAI_API_KEY=your_openai_api_key_here")
    print()
    print("Solution:")
    print("1. Get your OpenAI API key from: https://platform.openai.com/api-keys")
    print("2. Open backend/.env file")
    print("3. Replace the placeholder with your actual key:")
    print("   OPENAI_API_KEY=sk-your-actual-api-key-here")
    print("4. Save the file and restart the backend server")
    exit(1)

# Check if key looks valid (starts with sk-)
if not OPENAI_API_KEY.startswith('sk-'):
    print("[WARNING] API key doesn't start with 'sk-'")
    print("OpenAI API keys typically start with 'sk-'")
    print("Please verify your key is correct")
    print()

print(f"[OK] OPENAI_API_KEY found: {OPENAI_API_KEY[:10]}...{OPENAI_API_KEY[-4:]}")
print()

# Test the key
try:
    from openai import OpenAI
    print("Testing API key with OpenAI...")
    client = OpenAI(api_key=OPENAI_API_KEY)
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": "Say 'OK' if you can read this."}
        ],
        max_tokens=5
    )
    
    result = response.choices[0].message.content.strip()
    print(f"[SUCCESS] API key is valid!")
    print(f"Test response: {result}")
    print()
    print("Your LLM arrangement endpoint is ready to use!")
    print("Click the '🧠 LLM Arrange' button in the frontend to use it.")
    
except ImportError:
    print("[ERROR] OpenAI package not installed")
    print("Run: pip install openai")
except Exception as e:
    error_msg = str(e)
    if "quota" in error_msg.lower() or "insufficient_quota" in error_msg.lower() or "429" in error_msg:
        print(f"[WARNING] OpenAI API quota exceeded")
        print()
        print("Your API key is valid, but you've exceeded your quota.")
        print()
        print("Solution:")
        print("1. Add credits to your OpenAI account:")
        print("   https://platform.openai.com/account/billing")
        print("2. Or wait for your quota to reset")
        print()
        print("[INFO] The LLM endpoint is configured correctly and will work once you have credits.")
        print("       The setup is complete - you just need to add billing credits.")
    elif "api key" in error_msg.lower() or "invalid" in error_msg.lower():
        print(f"[ERROR] API key appears to be invalid: {error_msg}")
        print()
        print("Please check:")
        print("1. Your API key is correct (starts with 'sk-')")
        print("2. You have credits in your OpenAI account")
        print("3. The key hasn't been revoked")
    else:
        print(f"[ERROR] Test failed: {error_msg}")
        print("Please check your internet connection and try again")

print()

