from .gemini_client import get_response


def generate_answer(question, retrieved_documents):
    """Generate a final answer using retrieved context."""
    if not retrieved_documents:
        return "I don't have enough information to answer that question."

    context = "\n\n".join(retrieved_documents)

    prompt = f"""
You are a helpful AI assistant.

Answer the user's question using ONLY the provided context. If the answer is not available in the context, say that you don't have enough information.but do respond to greetings and goodbye messages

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