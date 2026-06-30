import streamlit as st

from chatbot.main import answer_question


def chat_area():
    st.title("RAG Assistant")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.write(message["content"])

    if not st.session_state.messages:
        with st.chat_message("assistant"):
            st.write("Hello 👋 I am your RAG assistant. How can I help you?")

    prompt = st.chat_input("Ask something...")

    if prompt:
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)

        try:
            answer = answer_question(prompt)
        except Exception as exc:
            answer = f"Sorry, I could not answer that right now. Error: {exc}"

        st.session_state.messages.append({"role": "assistant", "content": answer})
        with st.chat_message("assistant"):
            st.write(answer)