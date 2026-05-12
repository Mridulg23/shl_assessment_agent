import json
import pickle
from sklearn.metrics.pairwise import cosine_similarity


with open("data/faiss_index/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("data/faiss_index/vectors.pkl", "rb") as f:
    vectors = pickle.load(f)

with open("data/faiss_index/metadata.json", "r", encoding="utf-8") as f:
    metadata = json.load(f)


def retrieve(query, top_k=5):
    query_vector = vectorizer.transform([query])

    similarities = cosine_similarity(query_vector, vectors).flatten()

    ranked_indices = similarities.argsort()[::-1][:top_k]

    results = []

    for idx in ranked_indices:
        results.append(metadata[idx])

    return results