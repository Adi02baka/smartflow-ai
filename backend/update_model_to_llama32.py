#!/usr/bin/env python3
"""
Update .env file to use llama3.2:3b model
"""
from pathlib import Path

env_path = Path('.env')

if not env_path.exists():
    print("[ERROR] .env file not found!")
    exit(1)

# Read current content
content = env_path.read_text(encoding='utf-8')
lines = content.split('\n')

print("=" * 70)
print("Updating .env file to use llama3.2:3b")
print("=" * 70)
print()

updated_lines = []
ollama_model_updated = False
llm_model_updated = False

for line in lines:
    original_line = line
    
    # Update OLLAMA_MODEL
    if line.strip().startswith('OLLAMA_MODEL='):
        updated_lines.append('OLLAMA_MODEL=llama3.2:3b')
        ollama_model_updated = True
        print(f"Updated: {line.strip()} -> OLLAMA_MODEL=llama3.2:3b")
    # Update LLM_MODEL if it exists
    elif line.strip().startswith('LLM_MODEL='):
        updated_lines.append('LLM_MODEL=llama3.2:3b')
        llm_model_updated = True
        print(f"Updated: {line.strip()} -> LLM_MODEL=llama3.2:3b")
    else:
        updated_lines.append(line)

# If OLLAMA_MODEL wasn't found, add it
if not ollama_model_updated:
    # Add after the last line or at the end
    updated_lines.append('OLLAMA_MODEL=llama3.2:3b')
    print("Added: OLLAMA_MODEL=llama3.2:3b")

# Write back
updated_content = '\n'.join(updated_lines)
env_path.write_text(updated_content, encoding='utf-8')

print()
print("[OK] .env file updated successfully!")
print()
print("Updated configuration:")
print("  OLLAMA_MODEL=llama3.2:3b")
if llm_model_updated:
    print("  LLM_MODEL=llama3.2:3b")
print()
print("Next steps:")
print("  1. Restart the backend server to load the new configuration")
print("  2. Test the endpoint to verify it's working")

