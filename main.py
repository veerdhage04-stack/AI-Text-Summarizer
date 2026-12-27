
import os
from dotenv import load_dotenv
from google import genai
from rag_answer import answer_question

# Load environment variables
load_dotenv()

# Read API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Check whether API key exists
if not API_KEY:
    raise RuntimeError(
        "GEMINI_API_KEY is missing. Please add it to your .env file."
    )

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def summarize(text):
    """Summarize the given text into 3 bullet points."""

    if not text.strip():
        return "The file is empty. Please provide some text."

    prompt = f"""
    Summarize the following text in exactly 3 bullet points.

    Use simple English.
    Include only the most important information.
    Do not add information that is not present in the text.

    TEXT:
    {text}
    """

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt
        )

        if not response.text:
            return "Sorry, the AI returned an empty response."

        return response.text

    except Exception as error:
        print(f"Sorry, something went wrong: {error}")
        return "Unable to generate summary. Please try again."




def main():

    print("==============================")
    print("        DOCUMIND")
    print("==============================")
    print("1. Enter a text file path to summarize")
    print("2. Use /ask <question> to ask your PDFs")
    print("3. Type quit to exit")

    while True:

        user_input = input(
            "\nEnter your choice or command: "
        ).strip()

        if user_input.lower() == "quit":
            print("Thank you for using DocuMind!")
            break

        elif user_input.startswith("/ask "):

            question = user_input[5:].strip()

            if not question:
                print("Please enter a question after /ask.")
                continue

            try:
                print("\nSearching your documents...")

                answer, sources = answer_question(question)

                print("\n========== DOCUMIND ANSWER ==========")
                print(answer)

                print("\n========== SOURCE DOCUMENTS ==========")

                for source in sources:
                    print("-", source)

            except Exception as error:
                print(f"Unable to answer your question: {error}")

        else:

            file_path = user_input

            try:
                with open(file_path, "r", encoding="utf-8") as file:
                    text = file.read()

                print("\nGenerating summary...")

                result = summarize(text)

                print("\n========== SUMMARY ==========")
                print(result)
                print("=============================")

            except FileNotFoundError:
                print("Error: File not found. Check the file path.")

            except UnicodeDecodeError:
                print("Error: Unable to read this file.")

            except PermissionError:
                print("Error: Permission denied.")

            except OSError as error:
                print(f"File error: {error}")

if __name__ == "__main__":
    main()
