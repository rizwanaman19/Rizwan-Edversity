"""Demo 4: structured outputs. .parse() + a Pydantic class = a checked Python object.

Run: python 04_parse.py
"""

import os

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel


class LineItem(BaseModel):
    description: str
    quantity: float
    unit_price: float


class Invoice(BaseModel):
    invoice_number: str | None
    supplier: str
    invoice_date: str | None
    due_date: str | None
    currency: str | None
    total: float
    items: list[LineItem]


load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.environ["LLM_BASE_URL"])

with open("invoice.txt", "r", encoding="utf-8") as file:
    text = file.read()

response = client.chat.completions.parse(
    model=os.environ["LLM_MODEL"],
    messages=[
        {"role": "system", "content": "Extract the invoice. Write dates as YYYY-MM-DD. "
                                      "If a value is not in the text, use null. Never guess."},
        {"role": "user", "content": text},
    ],
    response_format=Invoice,
)
invoice = response.choices[0].message.parsed   # an Invoice object, not text

print(type(invoice))
print("Supplier:     ", invoice.supplier)
print("Total + 20%:  ", round(invoice.total * 1.2, 2))
print("First item:   ", invoice.items[0])
print("Items add up: ", sum(i.quantity * i.unit_price for i in invoice.items))
print()
print(invoice.model_dump_json(indent=2))
