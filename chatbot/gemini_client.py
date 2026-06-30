# import google.generativeai as genai
# import os
# from dotenv import load_dotenv

# load_dotenv()

# genai.configure(
#     api_key=os.getenv("GEMINI_API_KEY"))

# model=genai.GenerativeModel("gemini-1.5-flash")
# model = genai.GenerativeModel("gemini-2.5-flash")

# def get_response(question):
#     response=model.generate_content(question)
#     return response.text
    
# print("yes working")
 
from google import genai
import os
from dotenv import load_dotenv


load_dotenv()


client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_response(prompt):

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text