#!/usr/bin/env python3
"""Update backend configuration to use port 8000"""
from pathlib import Path

env_path = Path('.env')

if not env_path.exists():
    print("[ERROR] .env file not found!")
    exit(1)

# Read and update .env file
content = env_path.read_text(encoding='utf-8')
lines = content.split('\n')

print("=" * 60)
print("Updating configuration to port 8000")
print("=" * 60)
print()

updated_lines = []
for line in lines:
    if 'REDIRECT_URI' in line.upper() and '3000' in line:
        line = line.replace(':3000', ':8000')
        print(f"Updated REDIRECT_URI: {line.strip()}")
    updated_lines.append(line.rstrip())

# Write back
fixed_content = '\n'.join(updated_lines)
env_path.write_text(fixed_content, encoding='utf-8')

print()
print("[SUCCESS] .env file updated to use port 8000!")
print()
print("Updated REDIRECT_URI: http://127.0.0.1:8000/callback")
print()
print("Next: Update backend code and restart server")

