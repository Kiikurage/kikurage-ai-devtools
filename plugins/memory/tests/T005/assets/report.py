import csv
from collections import defaultdict

totals = defaultdict(int)
with open("records.csv", newline="") as f:
    for row in csv.DictReader(f):
        totals[(row["date"][:7], row["category"])] += int(row["amount"])
for (month, category), amount in sorted(totals.items()):
    print(f"{month} {category} {amount}円")
