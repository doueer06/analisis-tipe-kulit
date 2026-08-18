import streamlit as st

from src.data.storage import (
    authenticate_user,
    register_user,
    using_supabase,
)


def render_auth():

    # ======================================================
    # CEK JIKA SUDAH LOGIN
    # ======================================================

    if st.session_state.user:

        # Admin langsung ke halaman admin
        if st.session_state.user.get("role") == "admin":
            st.session_state.page = "Dashboard Admin"

        # User biasa langsung ke Home
        else:
            st.session_state.page = "Home"

        st.rerun()

    # ======================================================
    # JUDUL
    # ======================================================

    st.title("Login / Register")

    # ======================================================
    # TAB
    # ======================================================

    tabs = st.tabs([
        "Login",
        "Register"
    ])

    # ======================================================
    # LOGIN
    # ======================================================

    with tabs[0]:

        st.subheader("Login")

        with st.form(
            key="login_form"
        ):

            username = st.text_input(
                "Username atau Email"
                if using_supabase()
                else "Username"
            )

            password = st.text_input(
                "Password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Masuk"
            )

        # ==================================================
        # PROSES LOGIN
        # ==================================================

        if submitted:

            success, user = authenticate_user(
                username.strip(),
                password
            )

            if success:

                # Simpan data user
                st.session_state.user = user

                # ==========================================
                # REDIRECT BERDASARKAN ROLE
                # ==========================================

                if user.get("role") == "admin":

                    st.session_state.page = (
                        "Dashboard Admin"
                    )

                else:

                    st.session_state.page = (
                        "Home"
                    )

                # ==========================================
                # LANGSUNG JALANKAN HALAMAN BARU
                # ==========================================

                st.rerun()

            else:

                st.error(
                    "Username atau password salah."
                )

    # ======================================================
    # REGISTER
    # ======================================================

    with tabs[1]:

        st.subheader("Register")

        with st.form(
            key="register_form"
        ):

            username = st.text_input(
                "Username",
                key="register_username"
            )

            email = st.text_input(
                "Email",
                key="register_email"
            )

            password = st.text_input(
                "Password",
                type="password",
                key="register_password"
            )

            submitted = st.form_submit_button(
                "Daftar"
            )

        # ==================================================
        # PROSES REGISTER
        # ==================================================

        if submitted:

            success, message = register_user(
                username.strip(),
                email.strip(),
                password
            )

            if success:

                st.success(message)

                st.info(
                    "Silakan masuk menggunakan akun yang baru."
                )

            else:

                st.error(message)
