
import json
import os
import hashlib
import time

from pdf_reader import extract_text
from chunker import chunk_text
from embeddings import embed

CACHE_FILE = "embedding_cache.json"


def get_file_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def load_cache():
    if os.path.exists(CACHE_FILE):
        with open(CACHE_FILE, "r", encoding="utf-8") as file:
            return json.load(file)
    return {}


def save_cache(cache):
    with open(CACHE_FILE, "w", encoding="utf-8") as file:
        json.dump(cache, file)


def process_documents():
    documents_folder = "documents"
    cache = load_cache()

    total_chunks = 0
    newly_embedded = 0
    reused_embeddings = 0

    for filename in os.listdir(documents_folder):
        if not filename.lower().endswith(".pdf"):
            continue

        pdf_path = os.path.join(documents_folder, filename)
        print(f"\nProcessing: {filename}")

        extracted_text = extract_text(pdf_path)
        content_hash = get_file_hash(extracted_text)
        cache_key = f"{filename}:{content_hash}"

        chunks = chunk_text(
            extracted_text,
            size=500,
            overlap=50,
            source=filename
        )

        if cache_key not in cache:
            cache[cache_key] = {
                "filename": filename,
                "content_hash": content_hash,
                "chunks": []
            }

        document_chunks = cache[cache_key]["chunks"]
        completed = len(document_chunks)

        if completed:
            print(f"Resuming from chunk {completed + 1}.")

        if completed >= len(chunks):
            print("Using cached embeddings.")
            reused_embeddings += len(document_chunks)
        else:
            print("Generating embeddings...")

            for index in range(completed, len(chunks)):
                chunk = chunks[index]
                vector = embed(chunk["text"])

                document_chunks.append({
                    "text": chunk["text"],
                    "source": filename,
                    "embedding": vector
                })

                save_cache(cache)
                newly_embedded += 1

                print(f"Embedded chunk {index + 1}/{len(chunks)}")

                time.sleep(1.2)

        total_chunks += len(document_chunks)

    print("\n========== CACHE RESULTS ==========")
    print("Total chunks:", total_chunks)
    print("New embeddings generated:", newly_embedded)
    print("Cached embeddings reused:", reused_embeddings)


if __name__ == "__main__":
    process_documents()
