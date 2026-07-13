import streamlit as st

from database.crud import (
    create_user,
    verify_user,
    get_user_by_email
)


def auth_page():

    st.title("🤖 RAG Assistant")
    st.caption("Secure access to your AI workspace")

    login_tab, signup_tab = st.tabs(
        ["Login", "Create Account"]
    )
    # LOGIN
    with login_tab:

        email = st.text_input(
            "Email",
            key="login_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button(
            "Continue →",
            use_container_width=True,
            key="login_button"
        ):

            user = verify_user(
                email,
                password
            )

            if user:

                st.session_state.user = user

                st.success("Login successful!")

                st.rerun()

            else:

                st.error("Invalid email or password.")

     # CREATE ACCOUNT

    with signup_tab:

        name = st.text_input(
            "Name",
            key="signup_name"
        )

        email = st.text_input(
            "Email",
            key="signup_email"
        )

        password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )

        if st.button(
            "Continue →",
            use_container_width=True,
            key="signup_button"
        ):

            if get_user_by_email(email):

                st.error("Email already exists.")

            else:

                user_id = create_user(
                    name,
                    email,
                    password
                )

                user = get_user_by_email(email)

                st.session_state.user = user

                st.success("Account created successfully!")

                st.rerun()