from spherogram import Link
import csv
from pathlib import Path

knots = ["3_1", "4_1", "5_1", "5_2", "6_1"]

results = []

for name in knots:
    L = Link(name)
    jones = L.jones_polynomial()

    results.append({
        "knot_name": name,
        "jones_polynomial": str(jones)
    })

output_path = Path("outputs/jones_polynomials.csv")

with output_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["knot_name", "jones_polynomial"])
    writer.writeheader()
    writer.writerows(results)

for row in results:
    print(row["knot_name"], row["jones_polynomial"])

print(f"Saved to {output_path}")
from spherogram import Link
import csv
from pathlib import Path

knots = ["3_1", "4_1", "5_1", "5_2", "6_1"]

results = []

for name in knots:
    L = Link(name)
    jones = L.jones_polynomial()

    results.append({
        "knot_name": name,
        "jones_polynomial": str(jones)
    })

output_path = Path("outputs/jones_polynomials.csv")

with output_path.open("w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["knot_name", "jones_polynomial"])
    writer.writeheader()
    writer.writerows(results)

for row in results:
    print(row["knot_name"], row["jones_polynomial"])

print(f"Saved to {output_path}")
