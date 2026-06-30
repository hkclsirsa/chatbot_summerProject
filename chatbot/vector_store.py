# import faiss
# import numpy as np

# from knowledge_base import load_documents
# from embeding_model import create_document_embeddings


# # ==================================
# # STEP 1 : LOAD DOCUMENTS
# # ==================================

# print("STEP 1 : Loading Documents...\n")

# documents = load_documents()

# print("Total Documents :", len(documents))
# print()


# # ==================================
# # STEP 2 : CREATE EMBEDDINGS
# # ==================================

# print("STEP 2 : Creating Document Embeddings...\n")

# embeddings = create_document_embeddings(documents)

# # convert list to numpy array
# embeddings = np.array(
#     embeddings,
#     dtype="float32"
# )

# print("Embedding Shape :", embeddings.shape)
# print()


# # ==================================
# # STEP 3 : CREATE VECTOR DATABASE
# # ==================================

# print("STEP 3 : Creating FAISS Vector Database...\n")

# dimension = embeddings.shape[1]

# print("Embedding Dimension =", dimension)


# index = faiss.IndexFlatL2(dimension)

# print("Empty Vector Database Created.\n")


# # ==================================
# # STEP 4 : STORE EMBEDDINGS
# # ==================================

# print("STEP 4 : Storing Embeddings inside FAISS...\n")


# index.add(embeddings)


# print("Total Stored Vectors :", index.ntotal)
# print()


# # ==================================
# # STEP 5 : TEST SEARCH
# # ==================================

# query = "what is python"


# print("Searching for :", query)


# query_embedding = create_document_embeddings([query])


# query_embedding = np.array(
#     query_embedding,
#     dtype="float32"
# )


# distance, indices = index.search(
#     query_embedding,
#     k=1
# )


# print("\nTop matching document indexes:")
# print(indices)


# print("\nMatching Documents:")

# for i in indices[0]:
#     print(documents[i])
import faiss
import numpy as np

from .embeding_model import create_document_embeddings
from .knowledge_base import load_documents


def create_vector_store():
    """
    Creates a FAISS vector database from the knowledge base.

    Returns:
        index (faiss.Index): FAISS vector index
        documents (list): Original documents corresponding to embeddings
    """

    # ==================================
    # STEP 1 : LOAD DOCUMENTS
    # ==================================

    print("STEP 1 : Loading Documents...\n")

    documents = load_documents()

    print("Total Documents :", len(documents))
    print()

    # ==================================
    # STEP 2 : CREATE DOCUMENT EMBEDDINGS
    # ==================================

    print("STEP 2 : Creating Document Embeddings...\n")

    embeddings = create_document_embeddings(documents)

    embeddings = np.array(
        embeddings,
        dtype="float32"
    )

    print("Embedding Shape :", embeddings.shape)
    print()

    # ==================================
    # STEP 3 : CREATE FAISS VECTOR DATABASE
    # ==================================

    print("STEP 3 : Creating FAISS Vector Database...\n")

    dimension = embeddings.shape[1]

    print("Embedding Dimension :", dimension)

    index = faiss.IndexFlatL2(dimension)

    print("Empty Vector Database Created.\n")

    # ==================================
    # STEP 4 : STORE EMBEDDINGS
    # ==================================

    print("STEP 4 : Storing Embeddings inside FAISS...\n")

    index.add(embeddings)

    print("Total Stored Vectors :", index.ntotal)
    print()

    return index, documents


# ==================================
# TESTING
# ==================================

if __name__ == "__main__":

    index, documents = create_vector_store()

    print("Vector Store Created Successfully.")