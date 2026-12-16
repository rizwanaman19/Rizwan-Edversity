"""Demo 2: rules inside the schema. Field descriptions and Literal travel with the schema. No AI here.

Run: python 02_schema_rules.py
"""

import json
from typing import Literal

from pydantic import BaseModel, Field, ValidationError


class Document(BaseModel):
    doc_type: Literal["invoice", "receipt", "customer_email", "other"]
    date: str | None = Field(description="YYYY-MM-DD")
    total: float | None = Field(description="Final amount as a plain number")


# 1. This is what the model receives with every call: our descriptions are in it,
#    and doc_type is a fixed list ("enum").
print(json.dumps(Document.model_json_schema(), indent=2))

# 2. Literal accepts only the four labels, spelled exactly.
print(Document(doc_type="invoice", date="2026-11-03", total=423.0))

for label in ["Invoice", "bill", "unsure"]:
    try:
        Document(doc_type=label, date=None, total=None)
    except ValidationError as error:
        print(f"\n{label!r} is rejected:", error.errors()[0]["msg"])

# 3. The field names, in order. We use this for the CSV header in Demo 5.
print("\nmodel_fields:", list(Document.model_fields))
