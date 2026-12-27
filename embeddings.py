
import os
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Read API key
API_KEY = os.getenv("GEMINI_API_KEY")

# Create Gemini client
client = genai.Client(api_key=API_KEY)


def embed(text):
    """Convert text into a numerical embedding vector."""

    response = client.models.embed_content(
        model="gemini-embedding-001",
        contents=text
    )

    return response.embeddings[0].values

if __name__ == "__main__":

    sample_text = "An operating system manages computer hardware and software."

    vector = embed(sample_text)

    print("\n========== EMBEDDING TEST ==========")

    print("Embedding generated successfully!")

    print("Vector length:", len(vector))

    print("First 10 values:", vector[:10])