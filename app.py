
import time
import streamlit as st
import os
import tempfile

from pdf_reader import extract_text
from chunker import chunk_text
from embeddings import embed
from rag_answer import answer_question_from_chunks
from embedding_cache import get_file_hash, load_cache, save_cache

st.set_page_config(
    page_title="DocuMind - AI Document Assistant",
    page_icon="📚",
    layout="wide"
)

st.title("📚 DocuMind")
st.subheader("Your AI-Powered Document Assistant")

st.write(
    "Upload your PDF documents and ask questions "
    "to understand them better."
)

if "messages" not in st.session_state:
    st.session_state.messages = []

if "all_chunks" not in st.session_state:
    st.session_state.all_chunks = []

if "loaded_documents" not in st.session_state:
    st.session_state.loaded_documents = {}

st.sidebar.header("📂 Upload Documents")

uploaded_files = st.sidebar.file_uploader(
    "Choose PDF documents",
    type=["pdf"],
    accept_multiple_files=True
)

if uploaded_files:
    for uploaded_file in uploaded_files:

        if uploaded_file.name not in st.session_state.loaded_documents:

            with st.spinner(f"Processing {uploaded_file.name}..."):

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:
                    temp_file.write(uploaded_file.getvalue())
                    temp_path = temp_file.name

                try:
                    extracted_text = extract_text(temp_path)

                    chunks = chunk_text(
                        extracted_text,
                        size=500,
                        overlap=50,
                        source=uploaded_file.name
                    )

                    content_hash = get_file_hash(extracted_text)
                    cache = load_cache()

                    cache_key = f"{uploaded_file.name}:{content_hash}"

                    if cache_key not in cache:
                        cache[cache_key] = {
                            "filename": uploaded_file.name,
                            "content_hash": content_hash,
                            "chunks": []
                        }

                    document_chunks = cache[cache_key]["chunks"]

                    if len(document_chunks) >= len(chunks):
                        st.info("Using cached embeddings!")

                    else:
                        st.info("Generating new embeddings...")

                        for index in range(len(document_chunks), len(chunks)):
                            chunk = chunks[index]

                            vector = embed(chunk["text"])

                            document_chunks.append({
                                "text": chunk["text"],
                                "source": uploaded_file.name,
                                "embedding": vector
                            })

                            save_cache(cache)
                            time.sleep(1.2)

                    st.session_state.all_chunks.extend(document_chunks)

                    st.session_state.loaded_documents[
                        uploaded_file.name
                    ] = len(document_chunks)

                    st.sidebar.success(
                        f"Processed {uploaded_file.name}"
                    )

                finally:
                    os.remove(temp_path)

st.sidebar.header("📚 Loaded Documents")

for filename, count in st.session_state.loaded_documents.items():
    st.sidebar.write(f"📄 {filename} — {count} chunks")

if not st.session_state.loaded_documents:
    st.sidebar.info("No documents uploaded yet.")

st.header("💬 Chat with your Documents")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask a question about your documents...")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    if st.session_state.all_chunks:
        with st.chat_message("assistant"):
            with st.spinner("Finding your answer..."):
                answer, sources = answer_question_from_chunks(
                    question,
                    st.session_state.all_chunks
                )

            st.write(answer)
            st.write("**Sources:**", ", ".join(sources))

            st.session_state.messages.append({
                "role": "assistant",
                "content": answer,
                "sources": sources
            })
    else:
        st.warning("Please upload a PDF document first.")
