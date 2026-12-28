
import json

from embedding_cache import process_documents, load_cache
from rag_answer import answer_question_from_chunks


def run_evaluation():

    # Load evaluation questions
    with open("eval_questions.json", "r", encoding="utf-8") as file:
        questions = json.load(file)

    # Process documents and reuse saved embeddings
    print("Loading document embeddings...")
    process_documents()

    cache = load_cache()

    all_chunks = []

    for document in cache.values():
        all_chunks.extend(document["chunks"])

    print("\n========== DOCUMIND EVALUATION ==========")

    passed = 0
    failed = 0

    for index, item in enumerate(questions, start=1):

        question = item["question"]
        expected_keywords = item["expected_keywords"]

        answer, sources = answer_question_from_chunks(
            question,
            all_chunks
        )

        answer_lower = answer.lower()

        matched_keywords = [
            keyword for keyword in expected_keywords
            if keyword.lower() in answer_lower
        ]

        if matched_keywords:
            print(f"\nTest {index}: PASS")
            passed += 1
        else:
            print(f"\nTest {index}: FAIL")
            failed += 1

        print("Question:", question)
        print("Matched keywords:", matched_keywords)
        print("Answer:", answer)
        print("Sources:", sources)

    print("\n========== FINAL RESULTS ==========")
    print("Total questions:", len(questions))
    print("Passed:", passed)
    print("Failed:", failed)


if __name__ == "__main__":
    run_evaluation()
