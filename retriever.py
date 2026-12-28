import json
import numpy as np

from embeddings import embed
def cosine_similarity(a, b):
    """Calculate cosine similarity between two vectors."""

    a = np.array(a)
    b = np.array(b)

    similarity = np.dot(a, b) / (
        np.linalg.norm(a) * np.linalg.norm(b)
    )

    return float(similarity)


def load_embeddings():
    """Load all document embeddings from the JSON cache."""

    with open("embedding_cache.json", "r", encoding="utf-8") as file:
        cache = json.load(file)

    all_chunks = []

    for document in cache.values():
        all_chunks.extend(document["chunks"])

    return all_chunks

def retrieve(question, top_k=3):
    """Find the most relevant document chunks for a question."""

    # Convert question into an embedding
    question_embedding = embed(question)

    # Load all document chunks
    all_chunks = load_embeddings()

    # Calculate similarity scores
    results = []

    for chunk in all_chunks:
        score = cosine_similarity(
            question_embedding,
            chunk["embedding"]
        )

        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "score": score
        })

    # Sort by highest similarity score
    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Return top matching chunks
    return results[:top_k]


def retrieve_from_chunks(question, all_chunks, top_k=10):
    """Retrieve relevant chunks from an in-memory document collection."""

    question_embedding = embed(question)

    results = []

    for chunk in all_chunks:
        score = cosine_similarity(
            question_embedding,
            chunk["embedding"]
        )

        results.append({
            "text": chunk["text"],
            "source": chunk["source"],
            "score": score
        })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:top_k]


if __name__ == "__main__":

    question = "What is an operating system?"

    results = retrieve(question, top_k=3)

    print("\n========== RETRIEVAL RESULTS ==========")

    for index, result in enumerate(results, start=1):
        print(f"\nResult {index}")
        print("Source:", result["source"])
        print("Similarity:", result["score"])
        print("Text:", result["text"][:300])