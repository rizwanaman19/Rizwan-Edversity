"""Demo 4: classification. The model must pick one label from a fixed list (Literal).

Run: python 04_classify.py
"""

import os
from pathlib import Path
from typing import Literal

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

SYSTEM_PROMPT = """Classify the document.
"invoice" asks for payment. "receipt" proves a payment was made.
"customer_email" is a message from a customer. Anything else is "other"."""


class Label(BaseModel):
    doc_type: Literal["invoice", "receipt", "customer_email", "other"]


load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])

for name in ["banana_bread.txt", "email_question.txt", "invoice_greenleaf.txt", "receipt_corner_cafe.txt"]:
    text = Path("samples", name).read_text(encoding="utf-8")
    response = client.chat.completions.parse(
        model=os.environ["LLM_MODEL"],
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text},
        ],
        response_format=Label,
    )
    label = response.choices[0].message.parsed
    print(f"{label.doc_type:<15} {name}")

    if label.doc_type == "invoice":     # code can rely on the exact spelling
        print("                -> goes to the accounts team")

# Try it: delete "other" from the Literal and from the prompt. What does the recipe become now?
