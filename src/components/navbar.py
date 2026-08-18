import streamlit as st
from streamlit_option_menu import option_menu


def render_sidebar(current_page, user):

    # ==========================================================
    # ADMIN
    # ==========================================================

    if user and user.get("role") == "admin":

        col1, col2, col3 = st.columns([7, 1.2, 1.2])

        with col3:
            logout_clicked = st.button(
                "Logout",
                key="admin_logout_button"
            )

        if logout_clicked:
            return "Logout"

        return "Dashboard Admin"

    # ==========================================================
    # USER BIASA
    # ==========================================================

    if user:

        options = [
            "Home",
            "Produk",
            "Analisis",
            "Profil",
            "Logout"
        ]

        navigation_key = "main_navigation_user"

    # ==========================================================
    # BELUM LOGIN
    # ==========================================================

    else:

        options = [
            "Home",
            "Produk",
            "Analisis",
            "Login"
        ]

        navigation_key = "main_navigation_guest"

    # ==========================================================
    # VALIDASI CURRENT PAGE
    # ==========================================================

    if current_page not in options:
        current_page = options[0]

    # ==========================================================
    # NAVBAR USER / GUEST
    # ==========================================================

    selected = option_menu(
        menu_title=None,

        options=options,

        default_index=options.index(
            current_page
        ),

        orientation="horizontal",

        styles={
            "container": {
                "padding": "4px 0px",
                "background-color": "transparent",
                "border": "0px",
                "border-radius": "0px",
                "box-shadow": "none",
                "height": "64px",
            },

            "icon": {
                "display": "none",
            },

            "nav-link": {
                "font-size": "16px",
                "font-weight": "500",
                "text-align": "center",
                "margin": "6px 8px",
                "padding": "10px 14px",
                "color": "inherit",
                "--hover-color": "rgba(47, 125, 90, 0.14)",
                "border-radius": "10px",
            },

            "nav-link-selected": {
                "background-color": "rgba(47, 125, 90, 0.12)",
                "color": "#52A979",
                "font-size": "16px",
                "font-weight": "600",
                "text-align": "center",
                "margin": "6px 8px",
                "padding": "10px 14px",
                "border-radius": "10px",
            },
        },

        key=f"{navigation_key}_{current_page}",
    )

    return selected
