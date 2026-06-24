import streamlit as st
from chatbot.gemini_client import get_response


def chat_area():
    # Chat title
    st.title("RAG Assistant")
    # chat container
    chat_container = st.container()

    with chat_container:

        # Dummy messages for UI                       
        st.chat_message("assistant").write("Hello 👋 I am your RAG assistant. How can I help you?")
        st.chat_message("user").write("Explain my documents")
        st.chat_message("assistant").write( "Sure, I will search the knowledge base." )
           

# Input area at bottom
    prompt = st.chat_input(
        "Ask something...")
    
    if prompt:
       print("User Prompt:", prompt)
       answer = get_response(prompt)
       print("Gemini Answer:", answer)
       st.write(answer)