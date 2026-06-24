import streamlit as st

def sidebar():

    with st.sidebar:

        # Top logo
        st.image(
            "ui/assets/logo.png",
            width=80
        )

        st.title("My Chatbot")

        st.divider()


        # History section
        st.subheader("History")

        st.button("Python Chat")
        st.button("RAG Discussion")
        st.button("Streamlit Help")


        st.divider()


        # New chat section
        st.subheader("New Chat")

        st.button("➕ New Chat")


        # Space before profile
        st.markdown(
            "<br><br>",
            unsafe_allow_html=True
        )


        st.divider()



        # Profile section
        st.button("👤 Profile")
        st.button("⚙ Settings")