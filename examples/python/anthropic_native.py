"""
226·AI · Anthropic native protocol (preserves cache_control, tools, thinking)

Usage:
    pip install anthropic
    export RELAY_API_KEY="sk-..."
    python anthropic_native.py
"""
import os
from anthropic import Anthropic

client = Anthropic(
    base_url="https://api.226-ai.com",     # ⚠️ no /v1 suffix
    api_key=os.environ["RELAY_API_KEY"],
)

# --- Anthropic native with prompt caching (key differentiator) ---
message = client.messages.create(
    model="claude-sonnet-4-6",
    max_tokens=512,
    system=[
        {
            "type": "text",
            "text": "You are a code reviewer. " * 200,  # large system prompt
            "cache_control": {"type": "ephemeral"},
        }
    ],
    messages=[
        {"role": "user", "content": "Review: def add(a,b): return a+b"}
    ],
)

print(message.content[0].text)
print(f"\nUsage:")
print(f"  input_tokens         = {message.usage.input_tokens}")
print(f"  cache_read_tokens    = {message.usage.cache_read_input_tokens}")
print(f"  cache_create_tokens  = {message.usage.cache_creation_input_tokens}")
print(f"  output_tokens        = {message.usage.output_tokens}")
print(f"\n# Run this script twice — second run should show cache_read_tokens > 0,")
print(f"# meaning input cost dropped to 10% on the cached portion.")
