"""
226·AI · LangChain integration

Usage:
    pip install langchain langchain-openai langchain-anthropic
    export RELAY_API_KEY="sk-..."
    python chain.py
"""
import os
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

# OpenAI-compatible (works with any model on 226·AI)
chat = ChatOpenAI(
    base_url="https://api.226-ai.com/v1",
    api_key=os.environ["RELAY_API_KEY"],
    model="claude-sonnet-4-6",
    streaming=False,
    max_tokens=512,
)

resp = chat.invoke([
    SystemMessage("You are a senior software architect."),
    HumanMessage("How would you design a rate limiter for a multi-tenant API?")
])
print(resp.content)
