"""Demo 3: describe the shape of a record with Pydantic. No AI here.

Run: python 03_pydantic_basics.py
"""

from pydantic import BaseModel


class LineItem(BaseModel):
    description: str
    quantity: float
    unit_price: float


class Invoice(BaseModel):
    invoice_number: str | None   # text, or None when it's missing
    supplier: str
    currency: str | None
    total: float
    items: list[LineItem]        # a list of LineItem records


item = LineItem(description="A4 paper", quantity=10, unit_price=24.5)
print(item)
print(item.quantity * item.unit_price)

invoice = Invoice(
    invoice_number=None,
    supplier="Corner Cafe",
    currency=None,
    total=6.35,
    items=[LineItem(description="flat white", quantity=1, unit_price=3.40)],
)
print(invoice.supplier, invoice.total)
print(invoice.model_dump_json(indent=2))   # object -> JSON text (for a file)
