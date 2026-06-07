#!/usr/bin/env python3
import sys

for line in sys.stdin:
    line = line.strip()

    # Skip header
    if line.startswith("BillNo"):
        continue

    parts = line.split(";")
    if len(parts) < 3:
        continue

    qty_str = parts[2].replace(",", ".")  # Only needed if decimals
    try:
        qty = float(qty_str)
    except:
        continue

    print(f"Quantity\t{qty}")
