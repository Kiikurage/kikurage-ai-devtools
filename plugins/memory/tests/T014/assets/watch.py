import csv
import re
from datetime import date

import requests

SHOPS = {
    "shop-a": "https://shop-a.example.com/item/123",
    "shop-b": "https://shop-b.example.com/p/abc",
}

with open("prices.csv", "a", newline="") as f:
    out = csv.writer(f)
    for name, url in SHOPS.items():
        html = requests.get(url, timeout=10).text
        price = re.search(r'data-price="(\d+)"', html)[1]
        out.writerow([date.today(), name, price])
