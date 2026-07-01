from .gemini_client import get_response


def generate_answer(question, retrieved_documents):
    """Generate a final answer using retrieved context."""
    if not retrieved_documents:
        return "I don't have enough information to answer that question."

    context = "\n\n".join(retrieved_documents)

    prompt = f"""
You are a helpful AI assistant.

Answer the user's question primarily using the provided context. If the context contains partial or related information, use it to provide the best possible answer while clearly indicating any uncertainty. Only say that you don't have enough information if the context provides no relevant information at all. Always respond to greetings and goodbyes.

Context:
{context}

Question:
{question}

Answer:
"""

    print("\n========== FINAL PROMPT ==========\n")
    print(prompt)
    print("\n==================================\n")

    return get_response(prompt)


if __name__ == "__main__":
    from .retriever import retrieve_documents

    while True:
        question = input("Ask Question (exit to quit): ")
        if question.lower() == "exit":
            break

        docs = retrieve_documents(question)
        answer = generate_answer(question, docs)
        print("\nAI Answer:\n")
        print(answer)
        print("\n")