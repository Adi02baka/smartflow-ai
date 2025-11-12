#!/usr/bin/env python3
"""Quick script to check .env file configuration"""
from dotenv import load_dotenv
import os

load_dotenv()

print("=" * 60)
print("Spotify OAuth Configuration Check")
print("=" * 60)
print()

client_id = os.getenv('CLIENT_ID')
client_secret = os.getenv('CLIENT_SECRET')
redirect_uri = os.getenv('REDIRECT_URI')
api_base = os.getenv('SPOTIFY_API_BASE', 'https://api.spotify.com/v1')

print("Environment Variables Status:")
print(f"  CLIENT_ID: {'[OK] SET' if client_id else '[ERROR] NOT SET'}")
if client_id:
    print(f"    Value: {client_id[:20]}... (length: {len(client_id)})")

print(f"  CLIENT_SECRET: {'[OK] SET' if client_secret else '[ERROR] NOT SET'}")
if client_secret:
    print(f"    Value: {client_secret[:8]}... (length: {len(client_secret)})")

print(f"  REDIRECT_URI: {'[OK] SET' if redirect_uri else '[ERROR] NOT SET'}")
if redirect_uri:
    print(f"    Value: {redirect_uri}")

print(f"  SPOTIFY_API_BASE: {api_base}")
print()

all_configured = bool(client_id and client_secret and redirect_uri)

if all_configured:
    print("=" * 60)
    print("[SUCCESS] All required variables are configured!")
    print("=" * 60)
    print()
    print("Configuration looks good!")
    print()
    print("Next steps:")
    print("1. Make sure REDIRECT_URI matches your Spotify app settings:")
    print(f"   {redirect_uri}")
    print("2. Restart your backend server if it's running")
    print("3. Test the login at: http://localhost:3001")
else:
    print("=" * 60)
    print("[ERROR] Some variables are missing!")
    print("=" * 60)
    print()
    missing = []
    if not client_id:
        missing.append("CLIENT_ID")
    if not client_secret:
        missing.append("CLIENT_SECRET")
    if not redirect_uri:
        missing.append("REDIRECT_URI")
    print(f"Missing variables: {', '.join(missing)}")
    print()
    print("Please check your .env file in the backend directory.")

print()

