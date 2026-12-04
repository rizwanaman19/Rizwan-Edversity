"""Demo 5: last week's estimate vs the real token count from the provider.

Run: python 05_tokens_vs_estimate.py
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])

with open("sample.txt", "r", encoding="utf-8") as file:
    text = file.read()

estimate = round(len(text) / 4)  # the Week 1 rule of thumb

response = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    messages=[{"role": "user", "content": f"Reply with OK.\n\n{text}"}],
)

print(f"Week 1 estimate: {estimate:,} tokens")
print(f"Real count:      {response.usage.prompt_tokens:,} tokens (including our short instruction)")
