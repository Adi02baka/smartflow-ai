#!/usr/bin/env python3
"""Inspect .env file contents"""
from pathlib import Path

env_path = Path('.env')

print("=" * 60)
print("Inspecting .env file")
print("=" * 60)
print()

if not env_path.exists():
    print("[ERROR] .env file does not exist!")
    print(f"Expected location: {env_path.absolute()}")
else:
    print(f"[OK] .env file found at: {env_path.absolute()}")
    print(f"File size: {env_path.stat().st_size} bytes")
    print()
    
    try:
        content = env_path.read_text(encoding='utf-8')
        lines = content.split('\n')
        
        print(f"Total lines: {len(lines)}")
        print()
        print("File contents (masking secrets):")
        print("-" * 60)
        
        for i, line in enumerate(lines, 1):
            line = line.strip()
            if not line or line.startswith('#'):
                if line:
                    print(f"Line {i}: {line} (comment)")
                continue
            
            if '=' in line:
                parts = line.split('=', 1)
                key = parts[0].strip()
                value = parts[1].strip() if len(parts) > 1 else ""
                
                if 'SECRET' in key.upper():
                    display_value = f"[HIDDEN - {len(value)} chars]"
                else:
                    display_value = value
                
                print(f"Line {i}: {key} = {display_value}")
            else:
                print(f"Line {i}: {line} (no = sign)")
        
        print("-" * 60)
        print()
        
        # Check for required variables
        required = ['CLIENT_ID', 'CLIENT_SECRET', 'REDIRECT_URI']
        found = []
        missing = []
        
        for var in required:
            if f"{var}=" in content.upper():
                found.append(var)
            else:
                missing.append(var)
        
        print("Required variables check:")
        for var in found:
            print(f"  [OK] {var} found")
        for var in missing:
            print(f"  [MISSING] {var}")
        
    except Exception as e:
        print(f"[ERROR] Could not read file: {e}")

print()

