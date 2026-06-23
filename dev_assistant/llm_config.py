"""
Shared LLM configuration using Groq (free tier).
All agents import `groq_llm` from here.

Groq free tier limits (as of 2025):
  - llama-3.3-70b-versatile : 6,000 tokens/min, 500 req/day
  - llama-3.1-8b-instant    : 20,000 tokens/min, 14,400 req/day  ← faster/cheaper
  - mixtral-8x7b-32768      : 5,000 tokens/min, 14,400 req/day

Recommendation:
  - Use llama-3.3-70b-versatile for best output quality
  - Switch to llama-3.1-8b-instant if you hit rate limits
"""

import os
from crewai import LLM
from dotenv import load_dotenv

load_dotenv()
os.environ["CREWAI_DISABLE_CACHE"] = "true"

groq_llm = LLM(
    model="groq/llama-3.1-8b-instant",  # 20k TPM limit — 70b was hitting 12k
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.2,
    max_tokens=2048,  # also reduce this from 4096 to stay under limits
)

# Fallback: faster, higher rate limit
groq_llm_fast = LLM(
    model="groq/llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.2,
    max_tokens=2048,
)