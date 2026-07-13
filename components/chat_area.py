import streamlit as st

from database.crud import (
    create_conversation,
    save_message,
)

from chatbot.main import answer_question


def render_chat_area():

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "conversation_id" not in st.session_state:
        st.session_state.conversation_id = None

    st.title("RAG Assistant")

    # Display existing messages
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    if prompt := st.chat_input("Ask anything..."):

        # Create conversation only once
        if st.session_state.conversation_id is None:

            conversation_id = create_conversation(
                st.session_state.user["id"],
                prompt
            )

            st.session_state.conversation_id = conversation_id

        # Show user message
        st.session_state.messages.append(
            {
                "role": "user",
                "content": prompt,
            }
        )

        with st.chat_message("user"):
            st.markdown(prompt)

        # Save user message
        save_message(
            st.session_state.conversation_id,
            "user",
            prompt,
        )

        # Generate AI response
        response = answer_question(prompt)

        # Show AI response
        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response,
            }
        )

        with st.chat_message("assistant"):
            st.markdown(response)

        # Save AI response
        save_message(
            st.session_state.conversation_id,
            "assistant",
            response,
        )