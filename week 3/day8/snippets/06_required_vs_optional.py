"""Demo 6: missing is better than made up.

The receipt has no invoice number, no date and no currency.
Version A: currency is REQUIRED (str). Version B: currency may be missing (str | None).
Run: python 06_required_vs_optional.py
"""

import os

import openai
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

SYSTEM_PROMPT = ("Extract the receipt. If a value is not in the text, use null. Never guess. "
                 "Write numbers as plain numbers, like 6.35.")


class ReceiptRequired(BaseModel):
    supplier: str
    currency: str            # the model MUST write some currency
    total: float


class ReceiptOptional(BaseModel):
    supplier: str
    currency: str | None     # the model may say "missing"
    total: float


load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])

with open("receipt.txt", "r", encoding="utf-8") as file:
    text = file.read()

for shape in (ReceiptRequired, ReceiptOptional):
    for attempt in range(3):   # free models sometimes fail at random: try up to 3 times
        try:
            response = client.chat.completions.parse(
                model=os.environ["LLM_MODEL"],
                messages=[{"role": "system", "content": SYSTEM_PROMPT},
                          {"role": "user", "content": text}],
                response_format=shape,
            )
            receipt = response.choices[0].message.parsed
            print(f"{shape.__name__:<17} → {receipt}")
            break
        except openai.APIStatusError as error:
            print(f"{shape.__name__:<17} → error {error.status_code}: the model couldn't fit the shape")

# Look at currency. The receipt has none.
#   ReceiptRequired: the model must write SOMETHING. It either makes one up ('' or 'USD')
#                    or can't fit the shape at all (error 400). Both are bad.
#   ReceiptOptional: the model can say None: "not in the document". Honest.
