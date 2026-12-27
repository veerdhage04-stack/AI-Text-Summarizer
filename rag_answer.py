
from google import genai
import os
from dotenv import load_dotenv

from retriever import retrieve
from rag_prompt import build_rag_prompt

# Load Gemini API key
load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))



def answer_question(question):
    """Answer a question using retrieved document context."""

    # Step 1: Retrieve relevant chunks
    retrieved_chunks = retrieve(question, top_k=10)

    # Step 2: Build RAG prompt
    prompt = build_rag_prompt(question, retrieved_chunks)

    # Step 3: Send prompt to Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    # Step 4: Return answer and sources
    sources = list(set(
        chunk["source"] for chunk in retrieved_chunks
    ))

    return response.text, sources


if __name__ == "__main__":

    question = input("\nAsk DocuMind a question: ")

    answer, sources = answer_question(question)

    print("\n========== DOCUMIND ANSWER ==========")
    print(answer)

    print("\n========== SOURCE DOCUMENTS ==========")

    for source in sources:
        print("-", source)
