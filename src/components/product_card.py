import streamlit as st
import pandas as pd


def render_product_card(
    product,
    show_ingredients=False
):

    product_data = (
        product.to_dict()
        if hasattr(product, "to_dict")
        else dict(product)
    )

    image_url = (
        product_data.get("Images")
        or product_data.get("images")
    )

    with st.container():

        cols = st.columns([1, 2])

        # =====================================================
        # GAMBAR
        # =====================================================

        with cols[0]:

            if image_url:

                st.image(
                    image_url,
                    width=180
                )

            else:

                st.info("🧴 Tidak ada gambar")

        # =====================================================
        # INFORMASI PRODUK
        # =====================================================

        with cols[1]:

            st.markdown(
                f"### {product_data.get('Name', '-')}"
            )

            st.write(
                f"**Brand:** "
                f"{product_data.get('Brand', '-')}"
            )

            st.write(
                f"**Jenis:** "
                f"{product_data.get('Type', '-')}"
            )

            st.write(
                f"**Tipe Kulit:** "
                f"{product_data.get('Type_skin', '-')}"
            )

            reviewers = product_data.get("Total Reviewers", "-")

            if pd.notna(reviewers):
                reviewers = int(reviewers)

            st.write(
                f"**Reviewer:** "
                f"{reviewers}"
            )

            st.write(
                f"⭐ **Rating:** "
                f"{product_data.get('Rating', '-')}"
            )
            # =================================================
            # ALASAN REKOMENDASI
            # =================================================

            reasons = product_data.get(
                "recommendation_reasons",
                []
            )

            if reasons:

                st.write(
                    "**Mengapa direkomendasikan?**"
                )

                for reason in reasons:

                    st.write(
                        f"✓ {reason}"
                    )

            # =================================================
            # INGREDIENTS
            # =================================================

            if show_ingredients:

                ingredients = product_data.get(
                    "Ingredients"
                )

                if pd.notna(ingredients) and ingredients:

                    with st.expander(
                        "Lihat Ingredients"
                    ):

                        st.write(
                            ingredients
                        )