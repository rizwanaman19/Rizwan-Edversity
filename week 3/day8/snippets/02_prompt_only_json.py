"""Demo 2: just asking for JSON in the prompt. It works... until it doesn't.

Runs the same request 3 times and tries json.loads() on each reply.
Run: python 02_prompt_only_json.py
"""

import json
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])

with open("invoice.txt", "r", encoding="utf-8") as file:
    text = file.read()

prompt = "Extract invoice_number, supplier and total from this invoice as JSON.\n\n" + text

for attempt in range(1, 4):
    response = client.chat.completions.create(
        model=os.environ["LLM_MODEL"],
        messages=[{"role": "user", "content": prompt}],
    )
    reply = response.choices[0].message.content
    print(f"--- attempt {attempt}: what came back ---")
    print(repr(reply))  # repr() shows hidden characters like \n and the ``` fences
    try:
        data = json.loads(reply)
        print("json.loads worked. Keys:", list(data))
    except json.JSONDecodeError as error:
        print("json.loads FAILED:", error)
    print()
