import streamlit as st
from datetime import datetime

from src.data.storage import load_history_by_user
from src.components.product_card import render_product_card


BULAN = {
    1: "Januari",
    2: "Februari",
    3: "Maret",
    4: "April",
    5: "Mei",
    6: "Juni",
    7: "Juli",
    8: "Agustus",
    9: "September",
    10: "Oktober",
    11: "November",
    12: "Desember",
}


def format_date(timestamp):

    dt = datetime.fromisoformat(
        timestamp
    )

    return f"{dt.day} {BULAN[dt.month]} {dt.year}"


def render_history():

    if not st.session_state.user:

        st.warning(
            "Silakan login terlebih dahulu "
            "untuk melihat riwayat analisis."
        )

        return


    # ==========================================================
    # HALAMAN DETAIL RIWAYAT
    # ==========================================================

    if st.session_state.get(
        "history_page_mode"
    ) == "detail":

        entry = st.session_state.history_detail_entry


        # ======================================================
        # HEADER HASIL ANALISIS
        # ======================================================

        st.title("Detail Riwayat")

        st.write(
            f"**Tanggal:** "
            f"{format_date(entry['timestamp'])}"
        )

        st.success(
            f"Tipe Kulit: **{entry['skin_type']}**"
        )


        # ======================================================
        # KARAKTERISTIK KULIT
        # ======================================================

        if entry.get("characteristic"):

            st.write(
                entry["characteristic"]
            )


        st.markdown("---")


        # ======================================================
        # REKOMENDASI SKINCARE
        # ======================================================

        st.header("Rekomendasi Skincare")


        recommendations = entry.get(
            "recommendations",
            []
        )


        if not recommendations:

            st.info(
                "Tidak ada rekomendasi produk."
            )

        else:

            # ======================================================
            # KELOMPOKKAN BERDASARKAN TYPE
            # ======================================================

            categories = [
                "Facial Wash",
                "Toner",
                "Moisturizer",
                "Sunscreen"
            ]


            for category in categories:

                category_products = [

                    product

                    for product in recommendations

                    if product.get("Type") == category

                ]


                if not category_products:

                    continue


                st.subheader(category)


                for product in category_products:

                    render_product_card(
                        product,
                        show_ingredients=True
                    )


        # ======================================================
        # TOMBOL KEMBALI
        # ======================================================

        st.markdown("---")

        if st.button("← Kembali"):

            st.session_state.history_page_mode = None
            st.session_state.history_detail_entry = None

            st.rerun()


        return


    # ==========================================================
    # HALAMAN HISTORY NORMAL
    # ==========================================================

    st.title("History User")


    username = st.session_state.user[
        "username"
    ]


    history = sorted(

        load_history_by_user(username),

        key=lambda x: x["timestamp"],

        reverse=True

    )


    if not history:

        st.info(
            "Belum ada riwayat analisis. "
            "Lakukan analisis tipe kulit "
            "terlebih dahulu."
        )

        return


    # ==========================================================
    # HEADER TABLE
    # ==========================================================

    header_col1, header_col2, header_col3 = st.columns(
        [2, 1, 1]
    )

    header_col1.write("**Tanggal**")
    header_col2.write("**Hasil**")
    header_col3.write("**Aksi**")


    st.markdown(
        "──────────────────────────────────────────"
    )


    # ==========================================================
    # HISTORY LIST
    # ==========================================================

    for index, entry in enumerate(
        history,
        start=1
    ):

        tanggal = format_date(
            entry["timestamp"]
        )


        col1, col2, col3 = st.columns(
            [2, 1, 1]
        )


        col1.write(tanggal)

        col2.write(
            entry["skin_type"]
        )


        if col3.button(
            "Detail",
            key=f"detail_{index}"
        ):

            st.session_state.history_detail_entry = entry

            st.session_state.history_page_mode = (
                "detail"
            )

            st.rerun()


        st.markdown("---")