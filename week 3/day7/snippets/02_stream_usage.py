"""Demo 2: streaming AND getting the token counts, so we can show the cost.

Run: python 02_stream_usage.py
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])
MODEL = os.environ["LLM_MODEL"]
PRICE_IN, PRICE_OUT = 1.50, 7.50  # gemini-4-hydrogen paid price, $ per million tokens

stream = client.chat.completions.create(
    model=MODEL,
    messages=[{"role": "user", "content": "Give me five tips for a job interview."}],
    stream=True,
    stream_options={"include_usage": True},  # ask for the token counts at the end
)

usage = None
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end="", flush=True)
    if chunk.usage:  # only the last chunk has usage
        usage = chunk.usage
print()

if usage:
    cost = (usage.prompt_tokens * PRICE_IN + usage.completion_tokens * PRICE_OUT) / 1_000_000
    print(f"[{usage.prompt_tokens} in · {usage.completion_tokens} out · ${cost:.4f}]")
else:
    print("[this provider didn't report token usage]")
