#!/usr/bin/env bash
# 226·AI · Anthropic native /v1/messages curl example

set -euo pipefail

: "${RELAY_API_KEY:?RELAY_API_KEY env var required}"

curl https://api.226-ai.com/v1/messages \
  -H "x-api-key: $RELAY_API_KEY" \
  -H "anthropic-version: 2023-06-01" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-sonnet-4-6",
    "max_tokens": 256,
    "messages": [
      {"role": "user", "content": "What is the capital of France?"}
    ]
  }' | jq .
