import streamlit as st

from database.crud import (
    get_user_conversations,
    get_chat_history,
)


def sidebar():

    # ==========================
    # Hide Sidebar Header
    # ==========================

    hide_sidebar_header = """
    <style>
        div[data-testid="stSidebarHeader"]{
            display:none;
        }
    </style>
    """

    st.markdown(hide_sidebar_header, unsafe_allow_html=True)

    # ==========================
    # Initialize Session State
    # ==========================

    if "messages" not in st.session_state:
        st.session_state.messages = []

    if "conversation_id" not in st.session_state:
        st.session_state.conversation_id = None

    # ==========================
    # Sidebar
    # ==========================

    with st.sidebar:

        st.image(
            "assets/logo.png",
            width=70
        )

        st.title("My Chatbot")

        # ----------------------
        # New Chat
        # ----------------------

        if st.button("➕ New Chat", use_container_width=True):

            st.session_state.messages = []
            st.session_state.conversation_id = None

            st.rerun()

        st.divider()

        # ----------------------
        # Conversation History
        # ----------------------

        st.subheader("History")

        conversations = get_user_conversations(
            st.session_state.user["id"]
        )

        if conversations:

            for conversation in conversations:

                if st.button(
                    conversation["title"],
                    key=f'conversation_{conversation["id"]}',
                    use_container_width=True,
                ):

                    history = get_chat_history(
                        conversation["id"]
                    )

                    st.session_state.messages = [
                        {
                            "role": message["role"],
                            "content": message["content"]
                        }
                        for message in history
                    ]

                    st.session_state.conversation_id = conversation["id"]

                    st.rerun()

        else:
            st.caption("No conversations yet.")

        # ==========================
        # User Profile
        # ==========================

        st.divider()

        user = st.session_state.user

        st.markdown(f"### 👤 {user['name']}")
        st.caption(user["email"])

        if st.button(
            "🚪 Logout",
            use_container_width=True
        ):
            for key in [
                "user",
                "messages",
                "conversation_id"
            ]:
                st.session_state.pop(key, None)

            st.rerun()