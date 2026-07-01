import streamlit as st

from chatbot.main import answer_question


def chat_area():

    st.title("RAG Assistant")

    # ==========================
    # Initialize Session State
    # ==========================

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    # ==========================
    # Display Current Chat
    # ==========================

    if st.session_state.messages:

        for message in st.session_state.messages:
            with st.chat_message(message["role"]):
                st.write(message["content"])

    else:

        with st.chat_message("assistant"):
            st.write("Hello 👋 I am your RAG assistant. How can I help you?")

    # ==========================
    # Chat Input
    # ==========================

    prompt = st.chat_input("Ask something...")

    if prompt:

        # User Message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt
            }
        )

        with st.chat_message("user"):
            st.write(prompt)

        # Generate Answer
        try:
            answer = answer_question(prompt)

        except Exception as exc:
            answer = f"Sorry, I could not answer that right now.\n\n{exc}"

        # Assistant Message
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": answer
            }
        )

        with st.chat_message("assistant"):
            st.write(answer)