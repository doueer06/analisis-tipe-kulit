import streamlit as st
import pandas as pd


def render_product_detail(product):

    if product is None:
        st.error("Produk tidak ditemukan.")
        return

    st.set_page_config(
        page_title=product.get("Name", "Detail Produk"),
        layout="wide"
    )

    st.title("Detail Produk")

    st.markdown("---")

    image = product.get("Images", "")

    col_image, col_info = st.columns([1, 2])

    # =========================
    # GAMBAR
    # =========================

    with col_image:

        if (
            pd.notna(image)
            and str(image).strip()
        ):
            st.image(
                str(image),
                width=300
            )
        else:
            st.info(
                "Gambar produk tidak tersedia."
            )

    # =========================
    # INFORMASI
    # =========================

    with col_info:

        st.header(
            product.get("Name", "-")
        )

        st.markdown(
            f"""
            **Jenis:**  
            {product.get("Type", "-")}

            **Brand:**  
            {product.get("Brand", "-")}

            **Rating:**  
            ⭐ {product.get("Rating", "-")}

            **Total Ulasan:**  
            {product.get("Total Reviewers", "-")}

            **Tipe Kulit:**  
            {product.get("Type_skin", "-")}

            **Bahan-bahan:**  
            {product.get("Ingredients", "-")}
            """
        )