# 
import numpy as np

from vector_store import create_vector_store
from embeding_model import create_query_embedding


# ==================================
# CREATE VECTOR DATABASE ON START
# ==================================

print("Initializing Vector Store...\n")

index, documents = create_vector_store()

print("Vector Store Ready.\n")


def retrieve_documents(query, top_k=1):
    """
    Retrieve relevant documents from FAISS.

    Args:
        query (str): User question
        top_k (int): Number of chunks

    Returns:
        list: Relevant documents
    """

    # ==================================
    # STEP 1 : QUERY EMBEDDING
    # ==================================

    print("STEP 9 : Creating Query Embedding...\n")

    query_embedding = create_query_embedding(query)

    query_embedding = np.array(
        [query_embedding],
        dtype="float32"
    )

    print("Query converted into vector.\n")


    # ==================================
    # STEP 2 : SEARCH FAISS
    # ==================================

    print("STEP 10 : Searching Similar Documents...\n")

    distance, indices = index.search(
        query_embedding,
        top_k
    )


    # ==================================
    # STEP 3 : GET DOCUMENTS
    # ==================================

    results = []

    for idx in indices[0]:

        if idx != -1:
            results.append(documents[idx])


    print(f"Retrieved {len(results)} documents.\n")

    return results



# ==================================
# TESTING ONLY
# ==================================

if __name__ == "__main__":

    while True:

        question = input(
            "Ask Question (exit to quit): "
        )

        if question.lower() == "exit":
            break


        docs = retrieve_documents(question)


        print("\nRelevant Context:\n")

        for i, doc in enumerate(docs, 1):
            print(f"Document {i}")
            print(doc)
            print("-" * 50)