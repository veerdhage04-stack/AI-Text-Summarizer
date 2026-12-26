
import re
import os
from dotenv import load_dotenv
from google import genai

from prompts import (
    SYSTEM_PROMPT,
    summarize,
    key_points as key_points_prompt,
    generate_questions as questions_prompt
)


def split_sections(text):
    """
    Split a document into sections using
    headings and blank lines.
    """

    if not text.strip():
        return []

    # Split document wherever there is a blank line
    blocks = re.split(r"\n\s*\n", text.strip())

    sections = []
    pending_heading = ""

    for block in blocks:
        block = block.strip()

        if not block:
            continue

        # Detect common heading formats:
        # Markdown headings, numbered headings,
        # and short headings ending with a colon.
        is_heading = (
           re.match(r"^#{1,6}\s+", block)
          or re.match(r"^\d+(\.\d+)*[.)]?\s+\S", block)
    or (
        "\n" not in block
        and len(block) <= 80
        and not re.search(r"[.!?]$", block)
        )
    )

        if is_heading:
            pending_heading = block
        else:
            if pending_heading:
                block = pending_heading + "\n" + block
                pending_heading = ""

            sections.append(block)

    # Keep a heading even if it has no following paragraph
    if pending_heading:
        sections.append(pending_heading)

    return sections





# Load Gemini API configuration
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise RuntimeError("GEMINI_API_KEY is missing from .env")

client = genai.Client(api_key=API_KEY)

MODEL = "gemini-3.5-flash-lite"


def summarize_document(sections):
    """
    Summarize each section individually,
    then combine all section summaries.
    """

    if not sections:
        return "No sections found in the document."

    section_summaries = []

    # First LLM call for each section
    for i, section in enumerate(sections, start=1):

        print(f"Summarizing section {i}...")

        prompt = (
            SYSTEM_PROMPT
            + "\n\n"
            + summarize(section)
        )

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        if not response.text:
            raise RuntimeError(
                f"Empty response for section {i}"
            )

        section_summaries.append(response.text)

    # Combine all individual summaries
    combined_text = "\n\n".join(section_summaries)

    final_prompt = f"""
    {SYSTEM_PROMPT}

    Combine the following section summaries
    into one complete and coherent document summary.

    Make sure:
    - All important information is included.
    - The ideas connect naturally.
    - There are no unnecessary repetitions.
    - Do not invent information.

    SECTION SUMMARIES:

    {combined_text}
    """

    # Second LLM call to create final summary
    print("\nCombining section summaries...")

    final_response = client.models.generate_content(
        model=MODEL,
        contents=final_prompt
    )

    if not final_response.text:
        raise RuntimeError("Final summary is empty.")

    return final_response.text



def extract_key_points(combined_summary):
    """
    Extract 5-8 important key points
    from the combined document summary.
    """

    prompt = (
        SYSTEM_PROMPT
        + "\n\n"
        + key_points_prompt(combined_summary)
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    if not response.text:
        return "Unable to generate key points."

    return response.text


def generate_revision_questions(combined_summary):
    """Generate revision questions from the document."""

    prompt = (
        SYSTEM_PROMPT
        + "\n\n"
        + questions_prompt(combined_summary)
    )

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt
    )

    if not response.text:
        return "Unable to generate revision questions."

    return response.text




class Conversation:
    def __init__(self, summary):
        self.summary = summary
        self.asked = False

    def ask(self, question):
        if self.asked:
            return "You have already asked your follow-up question."

        prompt = f"""
        You are DocuMind, a helpful document assistant.

        Use the following document summary as context:
        {self.summary}

        Answer the user's question using only the information
        provided in the summary. If the answer is not available,
        say so clearly.

        Question: {question}
        """

        response = client.models.generate_content(
            model=MODEL,
            contents=prompt
        )

        self.asked = True

        if not response.text:
            return "Unable to generate an answer."

        return response.text




if __name__ == "__main__":

    with open("test_document.txt", "r", encoding="utf-8") as file:
        text = file.read()

    sections = split_sections(text)

    print("\n========== DOCUMIND ==========") 
    print("DOCUMENT: technology.txt")
    print("Total sections:", len(sections))

    print("\nGenerating document summary...")
    result = summarize_document(sections)

    conversation = Conversation(result)

    while True:
        print("\n========== DOCUMIND MENU ==========")
        print("1. summary")
        print("2. key_points")
        print("3. quiz_me")
        print("4. ask a follow-up question")
        print("5. exit")

        choice = input("\nEnter your choice: ").strip().lower()

        if choice in ["1", "summary"]:
            print("\n========== FINAL SUMMARY ==========")
            print(result)

        elif choice in ["2", "key_points"]:
            print("\nGenerating key points...")
            points = extract_key_points(result)
            print("\n========== KEY POINTS ==========")
            print(points)

        elif choice in ["3", "quiz_me"]:
            print("\nGenerating revision questions...")
            questions = generate_revision_questions(result)
            print("\n========== REVISION QUESTIONS ==========")
            print(questions)

        elif choice in ["4", "ask"]:
            question = input("Ask one question about the document: ")

            if question.strip():
                answer = conversation.ask(question)
                print("\nANSWER:")
                print(answer)

        elif choice in ["5", "exit", "quit"]:
            print("Thank you for using DocuMind!")
            break

        else:
            print("Invalid choice. Please try again.")
