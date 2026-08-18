from pathlib import Path
import streamlit as st

from src.pages.product_detail import render_product_detail
from src.data.data_loader import load_dataset
from src.data.recommender import create_recommender

from src.components.navbar import render_sidebar

from src.data.storage import ensure_storage_files, logout_user

from src.pages.admin import render_admin_dashboard
from src.pages.analysis import render_analysis
from src.pages.auth import render_auth
from src.pages.history import render_history
from src.pages.home import render_home
from src.pages.products import render_products
from src.pages.profile import render_profile


# ==========================================================
# DATASET
# ==========================================================

DATASET_PATH = (
    Path(__file__).parent
    / "dataset"
    / "Clean_dataset_preprocessed.csv"
)


def sync_streamlit_theme():
    """Expose Streamlit's active theme to the app's custom CSS."""
    st.iframe(
        """
        <script>
            const syncTheme = () => {
                const app = window.parent.document.querySelector(
                    '[data-testid="stApp"]'
                );

                if (!app) return;

                const colorScheme = window.parent
                    .getComputedStyle(app)
                    .colorScheme;

                app.dataset.skinmatchTheme = colorScheme.includes('dark')
                    ? 'dark'
                    : 'light';
            };

            syncTheme();
            window.setInterval(syncTheme, 400);
        </script>
        """,
        height=1,
    )


# ==========================================================
# MAIN
# ==========================================================

def main():

    st.set_page_config(
        page_title="Analisis Tipe Kulit",
        layout="wide"
    )

    sync_streamlit_theme()

    ensure_storage_files()

    # ======================================================
    # SESSION STATE
    # ======================================================

    if "page" not in st.session_state:
        st.session_state.page = "Home"

    if "user" not in st.session_state:
        st.session_state.user = None

    if "profile_page_mode" not in st.session_state:
        st.session_state.profile_page_mode = None

    # ======================================================
    # LOAD DATASET
    # ======================================================

    dataset = load_dataset(DATASET_PATH)

    if "dataset_path" not in st.session_state:
        st.session_state.dataset_path = str(DATASET_PATH)

    # ======================================================
    # DETAIL PRODUCT DARI URL
    # ======================================================

    product_id = st.query_params.get("product")

    if product_id is not None:

        try:

            product_index = int(product_id)

            if product_index in dataset.index:

                product = dataset.loc[
                    product_index
                ].to_dict()

                render_product_detail(product)

                return

            else:

                st.error("Produk tidak ditemukan.")
                return

        except (ValueError, TypeError):

            st.error("ID produk tidak valid.")
            return

    # ======================================================
    # SIDEBAR / NAVBAR
    # ======================================================

    page = render_sidebar(
        st.session_state.page,
        st.session_state.user
    )

    # ======================================================
    # UPDATE PAGE
    # ======================================================

    if page != st.session_state.page:

        # ----------------------------------------------
        # LOGOUT
        # ----------------------------------------------

        if page != st.session_state.page:

            if page == "Logout":

                logout_user()
                st.session_state.user = None
                st.session_state.page = "Home"

                # Reset state halaman
                st.session_state.history_page_mode = None
                st.session_state.history_detail_entry = None
                st.session_state.profile_page_mode = None

                st.rerun()

            # ==================================================
            # RESET STATE KHUSUS SAAT PINDAH HALAMAN
            # ==================================================

            st.session_state.history_page_mode = None
            st.session_state.history_detail_entry = None
            st.session_state.profile_page_mode = None

            st.session_state.page = page

        # ----------------------------------------------
        # PAGE BIASA
        # ----------------------------------------------

        st.session_state.page = page

    # ======================================================
    # RECOMMENDER
    # ======================================================

    if "recommender" not in st.session_state:

        st.session_state.recommender = create_recommender()
        
    # ======================================================
    # ROUTING
    # ======================================================

    page = st.session_state.page

    if page == "Home":

        render_home(dataset)

    elif page == "Produk":

        render_products(dataset)

    elif page == "Analisis":

        render_analysis(dataset)

    elif page == "History":

        render_history()

    elif page == "Profil":

        render_profile()

    elif page == "Login":

        render_auth()

    elif page == "Dashboard Admin":

        render_admin_dashboard(dataset)

    else:

        render_home(dataset)

# ==========================================================
# RUN
# ==========================================================

if __name__ == "__main__":
    main()
