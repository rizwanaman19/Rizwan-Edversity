"""Demo 1: without streaming vs with streaming. Same answer, very different feel.

Run: python 01_stream.py
"""

import time

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])
MODEL = os.environ["LLM_MODEL"]
QUESTION = [{"role": "user", "content": "Write a 150-word story about a robot who learns to bake."}]

print("--- without streaming (wait...) ---")
start = time.time()
response = client.chat.completions.create(model=MODEL, messages=QUESTION)
print(response.choices[0].message.content)
print(f"(first word after {time.time() - start:.1f}s)\n")

print("--- with streaming ---")
start = time.time()
first = None
stream = client.chat.completions.create(model=MODEL, messages=QUESTION, stream=True)
for chunk in stream:
    if chunk.choices and chunk.choices[0].delta.content:
        if first is None:
            first = time.time() - start
        print(chunk.choices[0].delta.content, end="", flush=True)
print(f"\n(first word after {first:.1f}s)")
