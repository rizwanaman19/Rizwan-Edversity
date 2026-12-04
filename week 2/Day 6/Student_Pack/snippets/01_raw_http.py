"""Demo 1: an LLM call is just an HTTP POST request with JSON in and JSON out.

No AI library here, only `requests` from Week 1. Run: python 01_raw_http.py
"""

import json
import os

import requests
from dotenv import load_dotenv

load_dotenv()  # reads LLM_API_KEY, LLM_BASE_URL and LLM_MODEL from .env

url = os.environ["LLM_BASE_URL"].rstrip("/") + "/chat/completions"
headers = {"Authorization": f"Bearer {os.environ['LLM_API_KEY']}"}
body = {
    "model": os.environ["LLM_MODEL"],
    "messages": [{"role": "user", "content": "Explain what an API is in one sentence."}],
}

print("POST", url)
response = requests.post(url, headers=headers, json=body, timeout=60)
print("Status:", response.status_code)

data = response.json()
print(json.dumps(data, indent=2))  # the whole JSON answer

if response.status_code == 200:
    print("\nJust the answer:", data["choices"][0]["message"]["content"])
