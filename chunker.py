from pdf_reader import extract_text
import os

def chunk_text(text, size=500, overlap=50, source="Unknown"):
    """
    Split text into smaller overlapping chunks.
    Keep track of the source document.
    """

    chunks = []
    start = 0

    while start < len(text):
        end = start + size

        chunk = {
            "text": text[start:end],
            "source": source
        }

        chunks.append(chunk)

        start += size - overlap

    return chunks

if __name__ == "__main__":

    documents_folder = "documents"

    all_chunks = []

    for filename in os.listdir(documents_folder):

        if filename.endswith(".pdf"):

            pdf_path = os.path.join(documents_folder, filename)

            extracted_text = extract_text(pdf_path)

            chunks = chunk_text(
                extracted_text,
                size=500,
                overlap=50,
                source=filename
            )

            all_chunks.extend(chunks)

    print("\n========== PDF CHUNKING RESULTS ==========")

    print("Total PDFs processed:", len(set(chunk["source"] for chunk in all_chunks)))

    print("Total chunks created:", len(all_chunks))

    print("\nFirst chunk:")
    print(all_chunks[0]["text"])

    print("\nSource document:")
    print(all_chunks[0]["source"])