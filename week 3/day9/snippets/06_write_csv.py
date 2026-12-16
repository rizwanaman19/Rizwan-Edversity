"""Demo 6: Pydantic objects -> rows -> a CSV that opens in any spreadsheet. No AI here.

Run: python 06_write_csv.py
"""

import csv
from typing import Literal

from pydantic import BaseModel


class Document(BaseModel):
    doc_type: Literal["invoice", "receipt", "customer_email", "other"]
    sender: str | None
    total: float | None


# Pretend the model gave us these (in DocExtract they come from extract()).
results = {
    "invoice_northwind.txt": Document(doc_type="invoice", sender="Northwind Supplies Ltd", total=423.0),
    "receipt_fuel.txt": Document(doc_type="receipt", sender="QUICKFUEL STATION 214", total=62.5),
    "banana_bread.txt": Document(doc_type="other", sender=None, total=None),
}

rows = []
for name, document in results.items():
    row = document.model_dump()     # Document -> dict
    row["file"] = name
    rows.append(row)

fieldnames = ["file"] + list(Document.model_fields)
with open("results_demo.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

print(open("results_demo.csv", encoding="utf-8").read())
# None becomes an empty cell: missing, not made up.
# Open results_demo.csv in Excel, Google Sheets or Numbers.
