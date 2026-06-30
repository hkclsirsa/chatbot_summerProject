import streamlit as st
import sys
import os
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__),"..")
    )
)

from components.sidebar import sidebar
from components.chat_area import chat_area


sidebar()

chat_area()
    
