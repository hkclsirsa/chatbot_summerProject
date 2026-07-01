import streamlit as st

def sidebar():
   

# Inject custom CSS
    hide_sidebar_header = """
    <style>
        div[data-testid="stSidebarHeader"] {
            
           display:none;
        }
    </style>
    """

    st.markdown(hide_sidebar_header, unsafe_allow_html=True)

    
#    st.markdown("""
#    <style>
#    section[data-testid="stSidebar"] * {
#     margin-top: 0 !important;
#     padding-top: 0 !important;}
#    </style>""", unsafe_allow_html=True)
    

    with st.sidebar:

        # Top logo
        st.image(
            "assets/logo.png",
            width=70
        )
        st.title("My Chatbot")

        # st.divider()
        #new chat
        st.button("➕ New Chat")
        # st.divider()
        # History section
        st.subheader("History")
        

        st.button("Python Chat")
        st.button("RAG Discussion")
        


        # st.divider()


        # New chat section
        # st.subheader("New Chat")

        # st.button("➕ New Chat")


        # Space before profile
        # st.markdown(
        #     "<br><br>",
        #     unsafe_allow_html=True
        # )


        # st.divider()



        # Profile section
        st.button("👤 Profile")
        st.button("⚙ Settings")