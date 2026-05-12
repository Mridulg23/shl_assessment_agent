import json


def load_catalog(path="data/catalog.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)