# DocuMind – AI-Powered Document Assistant

DocuMind is an AI-powered document processing application built using Python and Google's Gemini API. It helps students understand lengthy documents through summaries, key points, revision questions, and context-aware follow-up answers.

## Features

- **Text Summarization:** Summarizes text files into 3 bullet points.
- **Section Detection:** Splits documents into sections using headings and blank lines.
- **Section-wise Summarization:** Summarizes each section individually.
- **Combined Summary:** Combines individual section summaries into one coherent document summary.
- **Key Point Extraction:** Extracts 5–8 important points from the document.
- **Revision Questions:** Generates 3–5 questions with answers to help students revise.
- **Follow-up Conversation:** Allows users to ask one question about the document using its summary as context.
- **Error Handling:** Handles file and API errors.
- **Interactive Menu:** Provides options to summarize documents, extract key points, generate quizzes, ask follow-up questions, and exit.

## Technologies Used

- Python
- Google Gemini API
- google-genai
- python-dotenv
- Regular Expressions

## Project Structure

```text
AI-Text-Summarizer/
│
├── main.py
├── prompts.py
├── document_processor.py
├── article.txt
├── technology.txt
├── requirements.txt
├── README.md
├── .env
└── .gitignore
```

## Installation

1. Clone the repository:

   `git clone https://github.com/veerdhage04-stack/AI-Text-Summarizer.git`

2. Open the project folder :
      cd AI-Text-Summarizer

3. Install dependencies:

   `pip install -r requirements.txt`

4. Create a `.env` file in the project folder.

5. Add your Gemini API key:

   `GEMINI_API_KEY=your_api_key_here`

## How to Run

### 1. AI Text Summarizer

Run:

`python main.py`

Enter the path of a `.txt` file when prompted.

Type `quit` to exit.

### 2. DocuMind Document Processor

Run:

`python document_processor.py`

The application processes the sample document and generates:

- A combined document summary.
- Important key points.
- Revision questions with answers.
- An opportunity to ask one follow-up question.

## How It Works

1. Reads the document.
2. Splits it into smaller sections.
3. Summarizes each section using Gemini.
4. Combines section summaries into a coherent final summary.
5. Extracts key points and generates revision questions.
6. Uses the final summary as context to answer a follow-up question.

## Security

Never upload your `.env` file or Gemini API key to GitHub.

Make sure `.env` is included in `.gitignore`.

## Author

Created as a Python and Generative AI learning project.