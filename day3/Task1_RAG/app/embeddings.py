
import requests

OLLAMA_URL = "http://localhost:11434"
EMBEDDING_MODEL = "nomic-embed-text"


def create_embedding(text):
    response = requests.post(
        f"{OLLAMA_URL}/api/embed",
        json={
            "model": EMBEDDING_MODEL,
            "input": text
        },
        timeout=60
    )

    response.raise_for_status()

    data = response.json()
    return data["embeddings"][0]


if __name__ == "__main__":
    vector = create_embedding(
        "Customers can request a refund within 7 days."
    )

    print("Embedding generated successfully")
    print("Vector dimensions:", len(vector))
