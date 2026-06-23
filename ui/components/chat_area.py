import streamlit as st


def chat_area():

    # Chat title
    st.title("RAG Assistant")


    # chat container
    chat_container = st.container()


    with chat_container:

        # Dummy messages for UI
        st.chat_message("assistant").write(
            "Hello 👋 I am your RAG assistant. How can I help you?"
        )


        st.chat_message("user").write(
            "Explain my documents"
        )


        st.chat_message("assistant").write(
            "Sure, I will search the knowledge base."
        )


    # Input area at bottom
    prompt = st.chat_input(
        "Ask something..."
    )


    if prompt:

        st.chat_message("user").write(prompt)

        st.chat_message("assistant").write(
            "Processing your query..."
        )