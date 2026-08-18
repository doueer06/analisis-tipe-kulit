import streamlit as st
import pandas as pd
import streamlit.components.v1 as components


# ==========================================================
# CARD PRODUK
# ==========================================================

def render_product_grid_card(product, card_key):

    # ======================================================
    # DATA PRODUK
    # ======================================================

    product_id = product.get("_detail_id")

    image_url = product.get("Images")
    name = product.get("Name", "-")
    brand = product.get("Brand", "-")
    product_type = product.get("Type", "-")
    skin_list = product.get("Type_skin", "-")
    rating = product.get("Rating", "-")
    reviewers = product.get("Total Reviewers", "-")

    # ======================================================
    # BERSIHKAN DATA
    # ======================================================

    if pd.isna(name):
        name = "-"

    if pd.isna(brand):
        brand = "-"

    if pd.isna(product_type):
        product_type = "-"

    if pd.isna(skin_list):
        skin_list = "-"

    if pd.isna(rating):
        rating = "-"

    if pd.isna(reviewers):
        reviewers = "-"

    # ======================================================
    # IMAGE URL
    # ======================================================

    valid_image = (
        image_url is not None
        and not pd.isna(image_url)
        and str(image_url).strip() != ""
        and str(image_url).strip().lower() != "nan"
    )

    if valid_image:

        image_html = f"""
        <div class="product-image-box">

            <img
                src="{str(image_url).strip()}"
                class="product-image"
                alt="Gambar {name}"
            >

        </div>
        """

    else:

        image_html = """
        <div class="product-image-box">

            <div class="no-image">
                🧴
                <br>
                Tidak ada gambar
            </div>

        </div>
        """

    # ======================================================
    # URL DETAIL
    # ======================================================

    detail_url = f"?product={product_id}"

    # ======================================================
    # HTML CARD
    # ======================================================

    html = f"""
    <!DOCTYPE html>

    <html>

    <head>

        <meta charset="UTF-8">

        <style>

            * {{
                box-sizing: border-box;
            }}

            html,
            body {{
                margin: 0;
                padding: 0;

                width: 100%;

                background: transparent;

                font-family:
                    -apple-system,
                    BlinkMacSystemFont,
                    "Segoe UI",
                    sans-serif;
            }}


            /* ==================================================
               CARD
               ================================================== */

            .product-card {{

                width: 100%;

                height: 650px;

                padding: 16px;

                background: white;

                border: 1px solid #d9dde5;

                border-radius: 12px;

                display: flex;

                flex-direction: column;

                overflow: hidden;

            }}


            /* ==================================================
               IMAGE
               ================================================== */

            .product-image-box {{

                width: 100%;

                height: 260px;

                flex-shrink: 0;

                display: flex;

                align-items: center;

                justify-content: center;

                overflow: hidden;

                border-radius: 8px;

                background: white;

                margin-bottom: 18px;

            }}


            .product-image {{

                width: 220px;

                height: 240px;

                max-width: 100%;

                max-height: 100%;

                object-fit: contain;

                object-position: center;

                display: block;

            }}


            .no-image {{

                width: 100%;

                height: 240px;

                display: flex;

                align-items: center;

                justify-content: center;

                flex-direction: column;

                text-align: center;

                color: #888;

                font-size: 14px;

            }}


            /* ==================================================
               NAMA PRODUK
               ================================================== */

            .product-name {{

                font-size: 23px;

                font-weight: 700;

                line-height: 1.3;

                color: #343741;

                min-height: 60px;

                margin-bottom: 14px;

            }}


            /* ==================================================
               INFORMASI PRODUK
               ================================================== */

            .product-info {{

                font-size: 15px;

                line-height: 1.8;

                color: #4b5563;

            }}


            .product-info div {{

                margin-bottom: 3px;

            }}


            .product-info strong {{

                color: #343741;

            }}


            /* ==================================================
               RATING
               ================================================== */

            .product-rating {{

                margin-top: 12px;

                font-size: 16px;

                font-weight: 600;

                color: #374151;

            }}


            /* ==================================================
               REVIEWER
               ================================================== */

            .product-reviewers {{

                margin-top: 5px;

                font-size: 14px;

                color: #8a8f98;

            }}


            /* ==================================================
               TOMBOL DETAIL
               ================================================== */

            .detail-button {{

                display: flex;

                align-items: center;

                justify-content: center;

                width: 100%;

                height: 42px;

                margin-top: auto;

                padding: 9px 16px;

                border: 1px solid #d1d5db;

                border-radius: 7px;

                background: white;

                color: #374151;

                text-decoration: none;

                font-size: 14px;

                font-family:
                    -apple-system,
                    BlinkMacSystemFont,
                    "Segoe UI",
                    sans-serif;

                text-align: center;

                cursor: pointer;

                transition: background 0.2s ease;

            }}


            .detail-button:hover {{

                background: #f5f5f5;

                color: #374151;

            }}

        </style>

    </head>


    <body>

        <div class="product-card">

            <!-- =============================================
                 GAMBAR
                 ============================================= -->

            {image_html}


            <!-- =============================================
                 NAMA PRODUK
                 ============================================= -->

            <div class="product-name">

                {name}

            </div>


            <!-- =============================================
                 INFORMASI
                 ============================================= -->

            <div class="product-info">

                <div>

                    <strong>Brand:</strong>
                    {brand}

                </div>


                <div>

                    <strong>Type:</strong>
                    {product_type}

                </div>


                <div>

                    <strong>Tipe Kulit:</strong>
                    {skin_list}

                </div>

            </div>


            <!-- =============================================
                 RATING
                 ============================================= -->

            <div class="product-rating">

                ⭐ {rating}

            </div>


            <!-- =============================================
                 REVIEWER
                 ============================================= -->

            <div class="product-reviewers">

                {reviewers} reviewer

            </div>


            <!-- =============================================
                 DETAIL
                 ============================================= -->

            <a
                href="{detail_url}"
                target="_blank"
                class="detail-button"
            >

                Lihat Detail

            </a>

        </div>

    </body>

    </html>
    """

    # ======================================================
    # RENDER
    # ======================================================

    components.html(
        html,
        height=670,
        scrolling=False
    )


# ==========================================================
# HALAMAN PRODUK
# ==========================================================

def render_products(dataset):
    st.markdown("<div style='margin-top: 150px;'></div>", unsafe_allow_html=True)

    st.title("Produk Skincare")


    # ======================================================
    # SEARCH
    # ======================================================

    query = st.text_input(
        "🔍 Cari Produk",
        value=st.session_state.get(
            "products_search",
            ""
        ),
        key="products_search",
    )


    # ======================================================
    # FILTER
    # ======================================================

    col1, col2 = st.columns(2)


    # ======================================================
    # KATEGORI
    # ======================================================

    with col1:

        product_types = (
            dataset["Type"]
            .dropna()
            .astype(str)
            .unique()
            .tolist()
        )

        product_types = sorted(
            product_types
        )

        selected_type = st.selectbox(
            "Kategori Produk",
            ["Semua"] + product_types,
            key="product_type_filter",
        )


    # ======================================================
    # TIPE KULIT
    # ======================================================

    with col2:

        selected_skin = st.selectbox(
            "Tipe Kulit",
            [
                "Semua",
                "Oily",
                "Dry",
                "Combination",
                "Normal",
                "Sensitive",
            ],
            key="product_skin_filter",
        )


    # ======================================================
    # FILTER DATA
    # ======================================================

    filtered = dataset.copy()


    # Simpan index asli
    # sebagai ID untuk halaman detail

    filtered["_detail_id"] = filtered.index


    # ======================================================
    # SEARCH
    # ======================================================

    if query:

        search_name = (
            filtered["Name"]
            .astype(str)
            .str.contains(
                query,
                case=False,
                na=False,
            )
        )

        search_brand = (
            filtered["Brand"]
            .astype(str)
            .str.contains(
                query,
                case=False,
                na=False,
            )
        )

        filtered = filtered[
            search_name | search_brand
        ]


    # ======================================================
    # FILTER TYPE
    # ======================================================

    if selected_type != "Semua":

        filtered = filtered[
            filtered["Type"]
            .astype(str)
            == selected_type
        ]


    # ======================================================
    # FILTER SKIN TYPE
    # ======================================================

    if selected_skin != "Semua":

        filtered = filtered[
            filtered["Type_skin"]
            .astype(str)
            .str.contains(
                selected_skin,
                case=False,
                na=False,
            )
        ]


    # ======================================================
    # TIDAK ADA PRODUK
    # ======================================================

    if filtered.empty:

        st.warning(
            "Produk tidak ditemukan."
        )

        return


    # ======================================================
    # PAGINATION
    # ======================================================

    per_page = 20

    total_products = len(
        filtered
    )

    total_pages = (
        total_products
        + per_page
        - 1
    ) // per_page


    # ======================================================
    # VALIDASI HALAMAN
    # ======================================================

    if "products_page" not in st.session_state:

        st.session_state.products_page = 1


    if (
        st.session_state.products_page
        > total_pages
    ):

        st.session_state.products_page = (
            total_pages
        )


    if (
        st.session_state.products_page
        < 1
    ):

        st.session_state.products_page = 1


    current_page = (
        st.session_state.products_page
    )


    # ======================================================
    # DATA HALAMAN SAAT INI
    # ======================================================

    start = (
        current_page - 1
    ) * per_page

    end = (
        start + per_page
    )


    current_products = filtered.iloc[
        start:end
    ]


    # ======================================================
    # JUMLAH PRODUK
    # ======================================================

    st.write(
        f"Menampilkan "
        f"{len(current_products)} "
        f"dari "
        f"{total_products} produk"
    )


    # ======================================================
    # GRID PRODUK
    # ======================================================

    products = (
        current_products
        .to_dict("records")
    )


    for i in range(
        0,
        len(products),
        2
    ):

        col1, col2 = st.columns(
            2,
            gap="medium"
        )


        # ==================================================
        # CARD KIRI
        # ==================================================

        with col1:

            render_product_grid_card(
                products[i],
                card_key=f"product_{i}"
            )


        # ==================================================
        # CARD KANAN
        # ==================================================

        if i + 1 < len(products):

            with col2:

                render_product_grid_card(
                    products[i + 1],
                    card_key=f"product_{i + 1}"
                )


    # ======================================================
    # PAGINATION
    # ======================================================

    pagination_cols = st.columns(
        [1, 3, 1]
    )

    # ======================================================
    # PREVIOUS
    # ======================================================

    with pagination_cols[0]:

        if st.button(
            "◀",
            key="products_prev_page",
            use_container_width=True,
        ):

            st.session_state.products_page = max(
                1,
                st.session_state.products_page - 1,
            )

            st.rerun()

    # ======================================================
    # PAGE INFO
    # ======================================================

    with pagination_cols[1]:

        st.markdown(
            f"""
            <div
                style="
                    text-align: center;
                    padding-top: 8px;
                    font-size: 15px;
                "
            >
                Halaman {current_page} dari {total_pages}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ======================================================
    # NEXT
    # ======================================================

    with pagination_cols[2]:

        if st.button(
            "▶",
            key="products_next_page",
            use_container_width=True,
        ):

            st.session_state.products_page = min(
                total_pages,
                st.session_state.products_page + 1,
            )

            st.rerun()