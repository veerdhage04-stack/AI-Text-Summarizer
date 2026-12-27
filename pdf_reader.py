from pypdf import PdfReader


def extract_text(pdf_path):
    """Extract text from a PDF file."""
    reader = PdfReader(pdf_path)
    full_text = ""

    for page in reader.pages:
        page_text = page.extract_text()

        if page_text:
            full_text += page_text + "\n"

    return full_text


if __name__ == "__main__":
    pdf_path = "documents/Operating-System Notes.pdf"

    extracted_text = extract_text(pdf_path)

    print("\n========== EXTRACTED PDF TEXT ==========")
    print(extracted_text[:2000])

    print("\nTotal characters extracted:", len(extracted_text))