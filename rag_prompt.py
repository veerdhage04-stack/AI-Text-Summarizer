
def build_rag_prompt(question, retrieved_chunks):
    """Build a prompt using retrieved document chunks."""

    context = ""

    for index, chunk in enumerate(retrieved_chunks, start=1):
        context += f"""
Source: {chunk['source']}
Content: {chunk['text']}
"""

    prompt = f"""
You are DocuMind, a document question-answering assistant.

Answer the user's question using ONLY the information
provided in the document context below.

If the answer is not available in the context, reply exactly:
"not found in the documents"

Document Context:
{context}

User Question:
{question}

Answer:
"""

    return prompt


if __name__ == "__main__":
    from retriever import retrieve

    question = "What is an operating system?"

    # Retrieve relevant document chunks
    results = retrieve(question, top_k=3)

    # Build the RAG prompt
    prompt = build_rag_prompt(question, results)

    print("\n========== GENERATED RAG PROMPT ==========")
    print(prompt)

