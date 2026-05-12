import json
import os
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer


with open("data/catalog.json", "r", encoding="utf-8") as f:
    catalog = json.load(f)

texts = []
metadata = []

for item in catalog:
    text = f"""
    Name: {item.get('name', '')}
    Description: {item.get('description', '')}
    Type: {item.get('test_type', '')}
    """

    texts.append(text)
    metadata.append(item)

vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform(texts)

os.makedirs("data/faiss_index", exist_ok=True)

with open("data/faiss_index/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

with open("data/faiss_index/vectors.pkl", "wb") as f:
    pickle.dump(vectors, f)

with open("data/faiss_index/metadata.json", "w", encoding="utf-8") as f:
    json.dump(metadata, f, indent=2)

print("TF-IDF index created")