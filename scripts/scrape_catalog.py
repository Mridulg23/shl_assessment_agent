import json
import requests
from bs4 import BeautifulSoup

URL = "https://www.shl.com/solutions/products/product-catalog/"

response = requests.get(URL)

soup = BeautifulSoup(response.text, "html.parser")

catalog = []

cards = soup.find_all("a")

for card in cards:
    text = card.get_text(strip=True)
    href = card.get("href")

    if text and href:
        if "/products/" in href:
            item = {
                "name": text,
                "url": href if href.startswith("http") else f"https://www.shl.com{href}",
                "description": text,
                "test_type": "Unknown",
            }

            catalog.append(item)


with open("data/catalog.json", "w", encoding="utf-8") as f:
    json.dump(catalog, f, indent=2)


print("Catalog saved")