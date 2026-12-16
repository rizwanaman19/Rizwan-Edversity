"""Demo 5: Pydantic refuses data with the wrong shape. No AI here.

Run: python 05_validation.py
"""

from pydantic import BaseModel, ValidationError


class Invoice(BaseModel):
    invoice_number: str | None
    supplier: str
    total: float


good = '{"invoice_number": "INV-2291", "supplier": "Northwind", "total": 423.0}'
print(Invoice.model_validate_json(good))

almost = '{"invoice_number": null, "supplier": "Northwind", "total": "423.00"}'
print(Invoice.model_validate_json(almost))   # "423.00" is clearly a number: Pydantic converts it

bad = '{"supplier": "Northwind", "total": "about 423 pounds"}'
try:
    Invoice.model_validate_json(bad)
except ValidationError as error:
    print()
    print(error)   # says exactly which fields are wrong, and why
