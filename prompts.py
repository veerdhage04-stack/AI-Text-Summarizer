
SYSTEM_PROMPT = """
You are DocuMind, an intelligent document processing
assistant.

Your job is to help students understand documents
by summarizing content, extracting important points,
and generating revision questions.

Always use simple and clear English.
Use only the information provided in the document.
Do not invent facts or information.
"""


def summarize(text):
    return f"""
    Summarize the following document in simple English.

    Include the most important information.
    Keep the summary clear and meaningful.

    DOCUMENT:
    {text}
    """


def key_points(text):
    return f"""
    Extract 5 to 8 important key points from the
    following document.

    Present the points as bullet points.
    Use simple English.

    DOCUMENT:
    {text}
    """


def generate_questions(text):
    return f"""
    Generate 3 to 5 revision questions based on
    the following document.

    Provide the correct answer below each question.
    Use simple English.

    DOCUMENT:
    {text}
    """
