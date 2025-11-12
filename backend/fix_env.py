#!/usr/bin/env python3
"""Fix .env file issues"""
from pathlib import Path

env_path = Path('.env')

if not env_path.exists():
    print("[ERROR] .env file not found!")
    exit(1)

# Read current content
content = env_path.read_text(encoding='utf-8')
lines = content.split('\n')

print("=" * 60)
print("Fixing .env file")
print("=" * 60)
print()

fixed_lines = []
changes_made = []

for line in lines:
    original_line = line
    line = line.strip()
    
    if not line:
        continue
    
    # Fix Redirect_url to REDIRECT_URI
    if line.startswith('Redirect_url') or line.startswith('REDIRECT_URL'):
        line = line.replace('Redirect_url', 'REDIRECT_URI', 1)
        line = line.replace('REDIRECT_URL', 'REDIRECT_URI', 1)
        if original_line != line:
            changes_made.append(f"Fixed variable name: Redirect_url -> REDIRECT_URI")
    
    # Fix 127.0.0.1 to localhost
    if '127.0.0.1:3000' in line:
        line = line.replace('127.0.0.1:3000', 'localhost:3000')
        if original_line != line:
            changes_made.append("Fixed redirect URI: 127.0.0.1 -> localhost")
    
    # Remove spaces around = sign
    if ' = ' in line:
        line = line.replace(' = ', '=')
        if original_line != line:
            changes_made.append("Removed spaces around = sign")
    
    fixed_lines.append(line)

# Write back
fixed_content = '\n'.join(fixed_lines)
env_path.write_text(fixed_content, encoding='utf-8')

print(f"[OK] Fixed .env file")
print()

if changes_made:
    print("Changes made:")
    for change in changes_made:
        print(f"  - {change}")
else:
    print("No changes needed!")

print()
print("Updated file contents:")
print("-" * 60)
for line in fixed_lines:
    if line and not line.startswith('#'):
        if 'SECRET' in line.upper():
            parts = line.split('=', 1)
            if len(parts) == 2:
                print(f"{parts[0]}=[HIDDEN]")
            else:
                print(line)
        else:
            print(line)
print("-" * 60)
print()
print("Now run: python check_env.py to verify")

