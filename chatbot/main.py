from .generator import generate_answer
from .retriever import retrieve_documents


def answer_question(question: str) -> str:
    retrieved_documents = retrieve_documents(question)
    return generate_answer(question, retrieved_documents)


def main():
    print("Hello from chatbot!")


if __name__ == "__main__":
    main()
