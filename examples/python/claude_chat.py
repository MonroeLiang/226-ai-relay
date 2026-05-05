"""
226·AI · Claude API Python example (OpenAI-compatible)

Usage:
    pip install openai
    export RELAY_API_KEY="sk-..."
    python claude_chat.py
"""
import os
from openai import OpenAI

client = OpenAI(
    base_url="https://api.226-ai.com/v1",
    api_key=os.environ["RELAY_API_KEY"],
)

# --- Standard request ---
resp = client.chat.completions.create(
    model="claude-sonnet-4-6",
    messages=[
        {"role": "system", "content": "You are a senior Python engineer."},
        {"role": "user", "content": "Refactor this function to use a context manager:\n\ndef read_config(path):\n    f = open(path)\n    data = f.read()\n    f.close()\n    return data"},
    ],
    max_tokens=512,
)
print(resp.choices[0].message.content)
print(f"\nTokens: {resp.usage.prompt_tokens} → {resp.usage.completion_tokens}")

# --- Streaming ---
print("\n--- streaming demo ---")
stream = client.chat.completions.create(
    model="claude-sonnet-4-6",
    messages=[{"role": "user", "content": "Write a haiku about race conditions."}],
    stream=True,
)
for chunk in stream:
    delta = chunk.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
print()
