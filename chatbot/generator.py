# from google import genai
# from dotenv import load_dotenv
# import os

# from retriever import best_document


# load_dotenv()

# client = genai.Client(
#     api_key=os.getenv("GOOGLE_API_KEY")
# )


# MODEL = "gemini-2.5-flash"


# def generate_answer(question):

#     # STEP 1: Retrieve context
#     documents = best_document(question)


#     context = "\n\n".join(documents)


#     # STEP 2: Create RAG prompt

#     prompt = f"""
# You are a helpful AI assistant.

# Answer the user question using only the provided context.

# Context:
# {context}


# Question:
# {question}


# If the answer is not present in the context, say:
# "I don't have enough information."
# """


#     # STEP 3: Generate response

#     response = client.models.generate_content(
#         model=MODEL,
#         contents=prompt
#     )


#     return response.text



# # Testing

# if __name__ == "__main__":

#     question = input("Ask something: ")

#     answer = generate_answer(question)

#     print("\nAnswer:\n")
#     print(answer)
from gemini_client import generate_response



def generate_answer(
    question,
    retrieved_documents
):
    """
    Generate final answer using retrieved context.
    """


    context = "\n\n".join(
        retrieved_documents
    )


    prompt = f"""
You are a helpful AI assistant.

Answer the user's question using ONLY the provided context.(add enough exrra information according to your knowledge)

If the answer is not available in the context,
say that you don't have enough information.

Context:
{context}


Question:
{question}


Answer:
"""
    print("\n========== FINAL PROMPT ==========\n")
    print(prompt)
    print("\n==================================\n")

    answer = generate_response(prompt)

    return answer



# ==============================
# TESTING
# ==============================

if __name__ == "__main__":

    from retriever import retrieve_documents


    while True:

        question = input(
            "Ask Question (exit to quit): "
        )

        if question.lower() == "exit":
            break


        docs = retrieve_documents(
            question
        )


        answer = generate_answer(
            question,
            docs
        )


        print("\nAI Answer:\n")
        print(answer)
        print("\n")