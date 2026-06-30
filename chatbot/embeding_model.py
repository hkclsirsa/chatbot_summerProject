
# import google.generativeai as genai
# from dotenv import load_dotenv
# import os
# # import google.generativeai as genai

# load_dotenv()

# genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# EMBEDING_MODEL = "models/embedding-001" 


# # CREATE EMBEDINGS
# def creat_document_embeddings(documents):
#     document_embeddings = []
#     for document in documents:
#         response = genai.embed_content(
#             model=EMBEDING_MODEL,content=document,task_type="retrieval_document"
#         )
#         document_embeddings.append(response["embedding"])

#     return document_embeddings    
# # CRETE QUERY EMBEDINGS
# def create_query_embeddings(query):
#     response = genai.embed_content(
#         model=EMBEDING_MODEL,
#         content=query,
#         task_type="retrieval_query"
#     )
#     query_embedding = response["embedding"]
#     return query_embedding
# #TESTING
# if __name__ == "__main__":
#     from knowledge_base import load_documents
#     documents = load_documents()
#     document_embeddings = creat_document_embeddings(documents)
#     query_embedding = create_query_embeddings("what is python")
#     print("total docuent embedings :",len(document_embeddings))
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

# Create Gemini client
client = genai.Client(api_key=os.getenv("GOOGLE_API_KEY"))

EMBEDDING_MODEL = "gemini-embedding-001"


# CREATE DOCUMENT EMBEDDINGS
def create_document_embeddings(documents):
    document_embeddings = []

    for document in documents:
        response = client.models.embed_content(
            model=EMBEDDING_MODEL,
            contents=document,
            config={
                "task_type": "RETRIEVAL_DOCUMENT"
            }
        )

        document_embeddings.append(response.embeddings[0].values)

    return document_embeddings


# CREATE QUERY EMBEDDING
def create_query_embedding(query):
    response = client.models.embed_content(
        model=EMBEDDING_MODEL,
        contents=query,
        config={
            "task_type": "RETRIEVAL_QUERY"
        }
    )

    return response.embeddings[0].values


# TESTING
if __name__ == "__main__":
    from knowledge_base import load_documents

    documents = load_documents()

    document_embeddings = create_document_embeddings(documents)
    query_embedding = create_query_embedding("What is Python?")

    print("Total document embeddings:", len(document_embeddings))
    print("Embedding dimension:", len(query_embedding))
    