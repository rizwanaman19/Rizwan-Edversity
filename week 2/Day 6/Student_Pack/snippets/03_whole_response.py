"""Demo 3: look at everything that comes back, not just the text.

Run: python 03_whole_response.py
"""

import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])

response = client.chat.completions.create(
    model=os.environ["LLM_MODEL"],
    messages=[{"role": "user", "content": "Give me three names for a coffee shop."}],
)

print(response.model_dump_json(indent=2))  # the response object as JSON

print("\n--- the parts we use ---")
print("answer:  ", response.choices[0].message.content)
print("tokens:  ", response.usage.prompt_tokens, "in,", response.usage.completion_tokens, "out")
print("finish:  ", response.choices[0].finish_reason)  # "stop" = finished normally
print("model:   ", response.model)
