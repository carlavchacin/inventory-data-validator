import csv
from collections import Counter


def validate_inventory(file_path):
seen_skus = []
missing_fields = []
low_stock = []

with open(file_path, mode="r", newline="", encoding="utf-8") as f:
reader = csv.DictReader(f)
for line_num, row in enumerate(reader, start=2):
sku = row.get("SKU", "").strip()
name = row.get("Item_Name", "").strip()
qty_raw = row.get("Quantity", "").strip()

if not sku or not name or not qty_raw:
missing_fields.append(line_num)
continue

seen_skus.append(sku)

try:
qty = int(qty_raw)
if qty < 5:
low_stock.append((sku, name, qty))
except ValueError:
missing_fields.append(line_num)

duplicates = [sku for sku, count in Counter(seen_skus).items() if count > 1]

print(f"Total valid rows checked: {len(seen_skus)}")
print(f"Duplicate SKUs found: {duplicates or 'None'}")
print(f"Rows with missing/invalid data: {missing_fields or 'None'}")
print(f"Low stock items (<5 units): {low_stock or 'None'}")


if __name__ == "__main__":
validate_inventory("sample_inventory.csv")
