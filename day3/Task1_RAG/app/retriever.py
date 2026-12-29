
import json
from pathlib import Path

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from embeddings import create_embedding

DATA_DIR = Path(__file__).resolve().parents[1] / "data"
CHUNKS_FILE = DATA_DIR / "chunks.json"
VECTORS_FILE = DATA_DIR / "vectors.json"


def load_chunks():
    with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def cosine_score(a, b):
    a = np.array(a)
    b = np.array(b)

    denominator = np.linalg.norm(a) * np.linalg.norm(b)

    if denominator == 0:
        return 0.0

    return float(np.dot(a, b) / denominator)


def build_index():
    chunks = load_chunks()

    stored_vectors = {}

    if VECTORS_FILE.exists():
        stored_vectors = json.loads(
            VECTORS_FILE.read_text(encoding="utf-8")
        )

    vectors = {}
    updated = 0

    for chunk in chunks:
        chunk_id = chunk["id"]
        content_hash = chunk["content_hash"]

        existing = stored_vectors.get(chunk_id)

        if existing and existing["content_hash"] == content_hash:
            vectors[chunk_id] = existing
            continue

        embedding = create_embedding(chunk["text"])

        vectors[chunk_id] = {
            "content_hash": content_hash,
            "embedding": embedding
        }

        updated += 1

    with open(VECTORS_FILE, "w", encoding="utf-8") as file:
        json.dump(vectors, file)

    print("Embedding index updated:", updated)
    print("Total vectors:", len(vectors))


def hybrid_search(query, top_k=3):
    chunks = load_chunks()

    if not chunks:
        return []

    vectors = json.loads(
        VECTORS_FILE.read_text(encoding="utf-8")
    )

    query_embedding = create_embedding(query)

    documents = [chunk["text"] for chunk in chunks]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    try:
        tfidf_matrix = vectorizer.fit_transform(documents + [query])
        keyword_scores = cosine_similarity(
            tfidf_matrix[-1],
            tfidf_matrix[:-1]
        ).flatten()
    except ValueError:
        keyword_scores = np.zeros(len(chunks))

    results = []

    for index, chunk in enumerate(chunks):
        stored = vectors.get(chunk["id"])

        if not stored:
            continue

        semantic_score = cosine_score(
            query_embedding,
            stored["embedding"]
        )

        keyword_score = float(keyword_scores[index])

        combined_score = (
            0.7 * semantic_score +
            0.3 * keyword_score
        )

        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "metadata": chunk["metadata"],
            "semantic_score": round(semantic_score, 4),
            "keyword_score": round(keyword_score, 4),
            "score": round(combined_score, 4)
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":
    build_index()

    query = "How many days do customers have to request a refund?"

    results = hybrid_search(query)

    print("\nSearch results:")

    for result in results:
        print("\nSource:", result["source"])
        print("Score:", result["score"])
        print("Text:", result["text"])
