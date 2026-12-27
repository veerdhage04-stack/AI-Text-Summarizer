# DocuMind – AI-Powered Document Assistant

DocuMind is an AI-powered document assistant built using Python and Google's Gemini API. It helps students understand lengthy documents by generating summaries, extracting key points, creating revision questions, and answering questions directly from PDF documents using Retrieval-Augmented Generation (RAG).

## Features

### Document Processing
- Text summarization into 3 bullet points.
- Automatic section detection.
- Section-wise summarization.
- Combined document summaries.
- Key point extraction.
- Revision questions with answers.
- Context-aware follow-up questions.

### RAG-Based Question Answering
- Extracts text from PDF documents.
- Splits documents into overlapping text chunks.
- Generates vector embeddings using Gemini.
- Caches embeddings to avoid repeated API calls.
- Uses cosine similarity to find relevant document chunks.
- Answers questions using retrieved document context.
- Displays source document names.
- Responds with `not found in the documents` when the answer is unavailable in the retrieved context.

## Technologies Used

- Python
- Google Gemini API
- google-genai
- python-dotenv
- pypdf
- NumPy
- JSON
- Git and GitHub

## Project Structure

```text
DocuMind/
│
├── main.py
├── prompts.py
├── document_processor.py
├── pdf_reader.py
├── chunker.py
├── embeddings.py
├── embedding_cache.py
├── retriever.py
├── rag_prompt.py
├── rag_answer.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── documents/
    └── Add your PDF files here
```

**Note:** The `documents/` folder and generated `embedding_cache.json` are excluded from GitHub to protect personal documents and avoid uploading generated data.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/veerdhage04-stack/AI-Text-Summarizer.git
```

2. Open the project folder:

```bash
cd AI-Text-Summarizer
```

3. Install the dependencies:

```bash
pip install -r requirements.txt
```

4. Create a `.env` file in the project folder.

5. Add your Gemini API key:

```text
GEMINI_API_KEY=your_api_key_here
```

Never share or upload your actual API key.

6. Create a folder named `documents` and add your PDF files to it.

## How to Run

### 1. Generate PDF Embeddings

Run:

```bash
python embedding_cache.py
```

This extracts PDF text, creates chunks, generates embeddings, and saves them in a local JSON cache.

### 2. Start DocuMind

Run:

```bash
python main.py
```

Follow the interactive menu.

### 3. Ask Questions About Your PDFs

Enter a question using:

```text
/ask What is an operating system?
```

DocuMind retrieves relevant document chunks and generates an answer using the Gemini API.

It also displays the source documents used.

### 4. Summarize a Text File

Enter the path of a `.txt` file when prompted.

Type `quit` to exit the application.

## How RAG Works

1. **Text Extraction:** Extracts text from PDF files using pypdf.
2. **Chunking:** Splits extracted text into smaller overlapping chunks.
3. **Embedding:** Converts chunks into numerical vectors using Gemini embeddings.
4. **Caching:** Stores embeddings in JSON to avoid unnecessary API requests.
5. **Retrieval:** Uses cosine similarity to find the most relevant chunks for a question.
6. **Generation:** Sends the question and retrieved context to Gemini.
7. **Source Tracking:** Displays the document names used to generate the answer.

## Testing

The RAG pipeline was tested with:

- Questions answered using one PDF.
- Questions requiring information from two PDFs.
- Questions whose answers were not available in the documents.

## Security

- Keep your Gemini API key inside `.env`.
- Never upload `.env` to GitHub.
- Personal PDF documents and generated embedding caches are excluded using `.gitignore`.

## Author

Created as a Python and Generative AI learning project.
