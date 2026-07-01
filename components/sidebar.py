import streamlit as st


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

    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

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

        if st.button("➕ New Chat"):

            # Save current chat before clearing
            if st.session_state.messages:

                title = "New Chat"

                # Find first user message
                for message in st.session_state.messages:

                    if message["role"] == "user":

                        title = message["content"][:30]

                        if len(message["content"]) > 30:
                            title += "..."

                        break

                st.session_state.chat_history.append(
                    {
                        "title": title,
                        "messages": st.session_state.messages.copy()
                    }
                )

            # Start fresh chat
            st.session_state.messages = []

            st.rerun()

        

        # ----------------------
        # History
        # ----------------------

        st.subheader("History")


        for index, chat in enumerate(st.session_state.chat_history):

            col1, col2 = st.columns([4, 1])


            # Open chat button
            with col1:

                if st.button(
                    chat["title"],
                    key=f"open_{index}"
                ):

                    st.session_state.messages = chat["messages"].copy()

                    st.rerun()


            # Delete button
            with col2:

                if st.button(
                    "🗑",
                    key=f"delete_{index}"
                ):

                    st.session_state.chat_history.pop(index)

                    st.rerun()

        # ----------------------
        # Profile
        # ----------------------

        st.button("👤 Profile")
        st.button("⚙ Settings")