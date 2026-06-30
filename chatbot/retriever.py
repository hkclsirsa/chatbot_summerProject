import numpy as np

from .embeding_model import create_query_embedding
from .vector_store import create_vector_store


_index = None
_documents = None


def _ensure_index():
    global _index, _documents
    if _index is None or _documents is None:
        print("Initializing Vector Store...\n")
        _index, _documents = create_vector_store()
        print("Vector Store Ready.\n")
    return _index, _documents


def retrieve_documents(query, top_k=3):
    """Retrieve relevant documents from the FAISS vector store."""
    index, documents = _ensure_index()

    print("STEP 9 : Creating Query Embedding...\n")
    query_embedding = create_query_embedding(query)
    query_embedding = np.array([query_embedding], dtype="float32")
    print("Query converted into vector.\n")

    print("STEP 10 : Searching Similar Documents...\n")
    _, indices = index.search(query_embedding, top_k)

    results = []
    for idx in indices[0]:
        if idx != -1:
            results.append(documents[idx])

    print(f"Retrieved {len(results)} documents.\n")
    return results


if __name__ == "__main__":
    while True:
        question = input("Ask Question (exit to quit): ")
        if question.lower() == "exit":
            break

        docs = retrieve_documents(question)
        print("\nRelevant Context:\n")
        for i, doc in enumerate(docs, 1):
            print(f"Document {i}")
            print(doc)
            print("-" * 50)