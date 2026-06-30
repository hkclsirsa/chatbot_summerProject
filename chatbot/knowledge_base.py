DOCUMENTS = [
     "Python is a high level programming language.",

    "Machine Learning enables computers to learn from data.",

    "Flask is a lightweight Python web framework.",

    "FAISS is a vector database developed by Facebook for similarity search.",

    "Embeddings convert text into vectors that capture semantic meaning."


]
def load_documents():
    return DOCUMENTS

if __name__ == "__main__":
    documents = load_documents()
    print(documents)