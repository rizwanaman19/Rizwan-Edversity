"""Demo 1: JSON text <-> Python data. No AI here.

Run: python 01_json_recap.py
"""

import json

reply = '{"supplier": "Northwind Supplies Ltd", "total": 423.0, "paid": false, "po_number": null}'

data = json.loads(reply)          # JSON text -> Python dict
print(type(data), data)
print("Total with 20% tax:", round(data["total"] * 1.2, 2))   # a real number we can calculate with
print("paid is", data["paid"], "| po_number is", data["po_number"])  # false -> False, null -> None

print(json.dumps(data, indent=2))  # Python dict -> JSON text

# json.loads needs EXACTLY valid JSON. One extra word and it fails:
try:
    json.loads('Sure! Here is the JSON: {"total": 423.0}')
except json.JSONDecodeError as error:
    print("\nJSONDecodeError:", error)
