#!/usr/bin/env python3
"""Update REDIRECT_URI to use 127.0.0.1 instead of localhost"""
from pathlib import Path

env_path = Path('.env')

if not env_path.exists():
    print("[ERROR] .env file not found!")
    exit(1)

# Read current content
content = env_path.read_text(encoding='utf-8')
lines = content.split('\n')

print("=" * 60)
print("Updating REDIRECT_URI to use 127.0.0.1")
print("=" * 60)
print()

fixed_lines = []
updated = False

for line in lines:
    original_line = line
    
    # Update localhost to 127.0.0.1
    if 'REDIRECT_URI' in line.upper():
        if 'localhost' in line:
            line = line.replace('localhost', '127.0.0.1')
            updated = True
            print(f"Updated: {original_line.strip()}")
            print(f"     To: {line.strip()}")
    
    fixed_lines.append(line.rstrip())

if updated:
    # Write back
    fixed_content = '\n'.join(fixed_lines)
    env_path.write_text(fixed_content, encoding='utf-8')
    print()
    print("[SUCCESS] .env file updated!")
else:
    print("No changes needed - already using 127.0.0.1")

print()
print("Current REDIRECT_URI configuration:")
for line in fixed_lines:
    if 'REDIRECT_URI' in line.upper():
        print(f"  {line}")
print()
print("IMPORTANT: Make sure this matches your Spotify app settings!")
print("  Go to: https://developer.spotify.com/dashboard")
print("  Edit your app -> Redirect URIs")
print("  Add: http://127.0.0.1:3000/callback")
print()

