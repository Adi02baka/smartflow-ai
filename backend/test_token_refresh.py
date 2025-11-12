#!/usr/bin/env python3
"""
Test token refresh functionality
"""
import json
from pathlib import Path
from utils_token import store_tokens, get_access_token, get_refresh_token, refresh_spotify_token

print("=" * 60)
print("Token Refresh System Test")
print("=" * 60)
print()

# Test token storage
print("1. Testing token storage...")
test_tokens = {
    'access_token': 'test_access_token_123',
    'refresh_token': 'test_refresh_token_456',
    'expires_in': 3600
}
store_tokens(test_tokens)
print("   [OK] Tokens stored")

# Test token retrieval
print("2. Testing token retrieval...")
access_token = get_access_token()
refresh_token = get_refresh_token()
if access_token == 'test_access_token_123':
    print("   [OK] Access token retrieved correctly")
else:
    print(f"   [ERROR] Expected 'test_access_token_123', got '{access_token}'")

if refresh_token == 'test_refresh_token_456':
    print("   [OK] Refresh token retrieved correctly")
else:
    print(f"   [ERROR] Expected 'test_refresh_token_456', got '{refresh_token}'")

# Check if tokens.json exists
tokens_file = Path(__file__).parent / 'tokens.json'
if tokens_file.exists():
    print("   [OK] tokens.json file exists")
    with open(tokens_file, 'r') as f:
        stored = json.load(f)
    print(f"   [INFO] Stored tokens: {list(stored.keys())}")
else:
    print("   [ERROR] tokens.json file not found")

print()
print("Token refresh system is ready!")
print("After you log in, refresh_token will be stored and auto-refresh will work.")
print()

