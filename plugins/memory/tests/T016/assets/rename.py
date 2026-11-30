from pathlib import Path

RECEIPTS = Path("shared/receipts")

for pdf in sorted(RECEIPTS.glob("*.pdf")):
    print(pdf.name)
