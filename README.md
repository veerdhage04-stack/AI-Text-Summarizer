# DocuMind – AI-Powered Document Assistant

DocuMind is an AI-powered document assistant built using Python, Google's Gemini API, and Streamlit. It helps students understand lengthy documents by generating summaries, extracting key points, creating revision questions, and answering questions from PDF documents using Retrieval-Augmented Generation (RAG).

## Features

### 1. Document Processing
- Text summarization into 3 bullet points.
- Automatic section detection.
- Section-wise summarization.
- Combined document summaries.
- Key point extraction.
- Revision questions with answers.
- Context-aware follow-up questions.

### 2. RAG-Based Question Answering
- Extracts text from PDF documents.
- Splits documents into overlapping text chunks.
- Generates vector embeddings using Gemini.
- Caches embeddings to avoid repeated API calls.
- Uses cosine similarity to retrieve relevant chunks.
- Generates answers grounded in retrieved document context.
- Displays source document names.
- Responds with `not found in the documents` when information is unavailable in the retrieved context.

### 3. Streamlit Web Interface
- Upload multiple PDF documents.
- View uploaded documents in the sidebar.
- See the number of chunks processed for each document.
- Ask questions through an interactive chat interface.
- Receive answers based on uploaded documents.
- View source filenames for generated answers.
- Reuse cached embeddings to reduce unnecessary API requests.

### 4. Evaluation
- Includes 8 predefined evaluation questions.
- Checks generated answers against expected keywords.
- Displays PASS or FAIL for each question.
- Provides an overall evaluation result.

## Technologies Used

- Python
- Google Gemini API
- google-genai
- python-dotenv
- Streamlit
- pypdf
- NumPy
- JSON
- Git and GitHub

## Project Structure

```text
DocuMind/
│
├── app.py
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
├── eval_questions.json
├── evaluate.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── documents/
    └── Add your PDF files here
```

**Note:** The `documents/` folder and generated `embedding_cache.json` are excluded from GitHub to protect personal documents and avoid uploading generated data.

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/veerdhage04-stack/AI-Text-Summarizer.git
```

### 2. Open the project folder

```bash
cd AI-Text-Summarizer
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure your Gemini API key

Create a `.env` file in the project folder and add:

```text
GEMINI_API_KEY=your_api_key_here
```

Never share or upload your actual API key.

### 5. Add PDF documents

Create a folder named `documents` and add your PDF files if you want to use the command-line processing and evaluation scripts.

For the Streamlit interface, you can upload PDFs directly through the application.

## How to Run

### Option 1: Streamlit Web Application (Recommended)

Start the application:

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal, usually:

```text
http://localhost:8501
```

Then:

1. Upload one or more PDF documents using the sidebar.
2. Wait for the documents to be processed.
3. Enter a question in the chat interface.
4. Read the generated answer.
5. Check the source filenames displayed with the answer.

### Option 2: Command-Line Application

Run:

```bash
python main.py
```

Follow the interactive menu to summarize documents, extract key points, generate revision questions, and ask follow-up questions.

### Generate PDF Embeddings

To process PDFs stored in the `documents` folder, run:

```bash
python embedding_cache.py
```

This extracts PDF text, creates chunks, generates embeddings, and saves them in a local JSON cache.

## Evaluation

Run the evaluation script:

```bash
python evaluate.py
```

The script loads predefined questions from `eval_questions.json`, retrieves relevant document chunks, generates answers, and checks whether expected keywords appear in the answers.

### Evaluation Results

**Result: 8/8 tests passed (100% keyword-based pass rate).**

The evaluation covered questions about:

- Operating systems.
- Booting.
- Operating system functions.
- Resource management.
- Digital marketing.
- Bidirectional communication.
- Global reach.
- Cost-effectiveness.

The application was also tested with questions whose answers were not available in the uploaded documents to check its ability to avoid unsupported answers.

**Note:** The evaluation uses keyword matching. A passing result does not guarantee that every answer is factually perfect.

## How RAG Works

1. **Text Extraction:** Extracts text from PDF files using pypdf.
2. **Chunking:** Splits extracted text into smaller overlapping chunks.
3. **Embedding:** Converts chunks into numerical vectors using Gemini embeddings.
4. **Caching:** Stores embeddings in JSON to avoid unnecessary API requests.
5. **Retrieval:** Uses cosine similarity to find the most relevant chunks.
6. **Generation:** Sends the question and retrieved context to Gemini.
7. **Source Tracking:** Displays the source document names used to generate answers.

## Known Limitations

- Answer quality depends on the content and quality of uploaded PDF documents.
- Scanned PDFs may require OCR before their text can be extracted.
- The free Gemini API tier may impose request limits.
- Evaluation currently uses keyword matching rather than advanced semantic evaluation.
- Answers are limited by the information available in the retrieved document chunks.
- Embeddings and uploaded document processing are intended for the current local application session and cache.

## Security

- Keep your Gemini API key inside `.env`.
- Never upload `.env` to GitHub.
- Personal PDF documents and generated embedding caches are excluded using `.gitignore`.

## Author

Created as a Python and Generative AI learning project.

GitHub: https://github.com/veerdhage04-stack/AI-Text-Summarizer