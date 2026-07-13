import streamlit as st
import sys
import os
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__),"..")
    )
)

from components.sidebar import sidebar
from components.chat_area import render_chat_area
from components.auth import auth_page

if "user" not in st.session_state:

    auth_page()

else:

    sidebar()

    render_chat_area()


