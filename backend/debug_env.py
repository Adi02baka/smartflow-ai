#!/usr/bin/env python3
"""Debug .env file loading issues"""
from pathlib import Path
from dotenv import load_dotenv
import os

env_path = Path('.env')

print("=" * 60)
print("Debugging .env File Loading")
print("=" * 60)
print()

# Check file
if not env_path.exists():
    print("[ERROR] .env file does not exist!")
else:
    print(f"[OK] File exists: {env_path.absolute()}")
    print(f"File size: {env_path.stat().st_size} bytes")
    print()
    
    # Read raw content
    try:
        raw_content = env_path.read_bytes()
        print(f"Raw bytes (first 200): {raw_content[:200]}")
        print()
        
        # Try different encodings
        for encoding in ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']:
            try:
                content = raw_content.decode(encoding)
                print(f"Decoded with {encoding}:")
                print(repr(content[:200]))
                print()
                break
            except:
                continue
        
        # Read as text
        content = env_path.read_text(encoding='utf-8')
        lines = content.split('\n')
        
        print(f"Total lines: {len(lines)}")
        print()
        print("Line-by-line analysis:")
        print("-" * 60)
        
        for i, line in enumerate(lines, 1):
            print(f"Line {i}: {repr(line)}")
            if '=' in line:
                parts = line.split('=', 1)
                key = parts[0].strip()
                value = parts[1].strip() if len(parts) > 1 else ""
                print(f"  -> Key: {repr(key)}, Value: {repr(value)}")
        
        print("-" * 60)
        print()
        
        # Try loading with dotenv
        print("Attempting to load with python-dotenv:")
        load_dotenv(env_path, override=True)
        
        client_id = os.getenv('CLIENT_ID')
        client_secret = os.getenv('CLIENT_SECRET')
        redirect_uri = os.getenv('REDIRECT_URI')
        
        print(f"  CLIENT_ID: {repr(client_id)}")
        print(f"  CLIENT_SECRET: {repr(client_secret)}")
        print(f"  REDIRECT_URI: {repr(redirect_uri)}")
        print()
        
        # Check for common issues
        print("Checking for common issues:")
        if content.strip():
            if 'REDIRECT_URI' in content:
                # Find the line
                for line in lines:
                    if 'REDIRECT_URI' in line:
                        print(f"  Found REDIRECT_URI line: {repr(line)}")
                        if '=' in line:
                            parts = line.split('=', 1)
                            key = parts[0].strip()
                            value = parts[1].strip() if len(parts) > 1 else ""
                            print(f"    Parsed key: {repr(key)}")
                            print(f"    Parsed value: {repr(value)}")
                            if key != 'REDIRECT_URI':
                                print(f"    [ISSUE] Key has extra characters!")
                            if not value:
                                print(f"    [ISSUE] Value is empty!")
        else:
            print("  [ISSUE] File appears empty or only whitespace")
        
    except Exception as e:
        print(f"[ERROR] Could not read file: {e}")
        import traceback
        traceback.print_exc()

print()

