import pandas as pd
import streamlit as st
from datetime import datetime
from pathlib import Path
from src.data.data_loader import load_dataset, save_dataset
from src.data.storage import delete_user, load_users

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
    dt = datetime.fromisoformat(timestamp)
    return f"{dt.day} {BULAN[dt.month]} {dt.year}"

PRODUCT_CATEGORIES = [
    "Moisturizer",
    "Toner",
    "Serum",
    "Cleanser",
    "Sunscreen",
]

SKIN_TYPES = ["Oily", "Dry", "Sensitive", "All Skin Type"]


def render_admin_dashboard(dataset):
    if not st.session_state.user or st.session_state.user.get("role") != "admin":
        st.warning("Akses admin hanya untuk pengguna dengan role admin.")
        return

    tabs = st.tabs(["Kelola Produk", "Kelola User"]) 

    with tabs[0]:
        render_manage_products()

    with tabs[1]:
        render_manage_users()


def render_manage_products():
    # Check if we're in add/edit product mode
    if st.session_state.get("admin_page_mode") == "add_product":
        render_product_form(
            product=None,
            row_index=None,
        )
        return
    
    if st.session_state.get("admin_page_mode") == "edit_product":
        render_product_form(
            product=st.session_state.get("admin_edit_product"),
            row_index=st.session_state.get("admin_edit_product_index"),
        )
        return
    
    # Show Manage Products list
    products_df = load_dataset(Path(st.session_state.dataset_path))

    st.markdown("### Kelola Produk")

    search_query = st.text_input(
        "Cari Produk",
        value=st.session_state.get("admin_product_search", ""),
        key="admin_product_search",
    )
    selected_category = st.selectbox("Kategori", ["Semua"] + PRODUCT_CATEGORIES, index=0)

    # Add product button after category filter, on the right
    button_col1, button_col2 = st.columns([0.85, 0.15])
    with button_col2:
        if st.button("+ Tambah Produk", key="show_add_product_button", use_container_width=True):
            st.session_state.admin_page_mode = "add_product"
            st.rerun()

    filtered = products_df.copy()
    if search_query:
        filtered = filtered[
            filtered["Name"].str.contains(search_query, case=False, na=False)
            | filtered["Brand"].str.contains(search_query, case=False, na=False)
        ]

    if selected_category != "Semua":
        filtered = filtered[filtered["Type"] == selected_category]

    st.markdown("---")

    total_products = len(filtered)

    per_page = 20
    if "admin_products_page" not in st.session_state:
        st.session_state.admin_products_page = 1
    total_pages = max(1, (total_products + per_page - 1) // per_page)
    if st.session_state.admin_products_page > total_pages:
        st.session_state.admin_products_page = total_pages

    page = st.session_state.admin_products_page
    start = (page - 1) * per_page
    end = start + per_page
    current_products = filtered.iloc[start:end].reset_index()

    if total_products == 0:
        st.warning("Produk tidak ditemukan.")
        return

    st.write(f"Menampilkan {len(current_products)} dari {total_products} produk")

    header_cols = st.columns([1, 4, 3, 2, 2, 3])
    header_cols[0].markdown("<div style='text-align:center'><b>No</b></div>", unsafe_allow_html=True)
    header_cols[1].markdown("<div style='text-align:center'><b>Nama Produk</b></div>", unsafe_allow_html=True)
    header_cols[2].markdown("<div style='text-align:center'><b>Brand</b></div>", unsafe_allow_html=True)
    header_cols[3].markdown("<div style='text-align:center'><b>Kategori</b></div>", unsafe_allow_html=True)
    header_cols[4].markdown("<div style='text-align:center'><b>Tipe Kulit</b></div>", unsafe_allow_html=True)
    header_cols[5].markdown("<div style='text-align:center'><b>Kelola</b></div>", unsafe_allow_html=True)
    st.divider()

    for row_number, row in enumerate(current_products.itertuples(index=False), start=start + 1):
        col_no, col_name, col_brand, col_type, col_skin, col_action = st.columns([1, 4, 3, 2, 2, 3])
        col_no.markdown(
            f"<div style='text-align:center;color:black;font-weight:500'>{row_number}</div>",
            unsafe_allow_html=True,
        )
        col_name.write(getattr(row, "Name", "-"))
        col_brand.write(getattr(row, "Brand", "-"))
        col_type.write(getattr(row, "Type", "-"))
        col_skin.write(getattr(row, "Type_skin", "-"))

        row_index = getattr(row, "index", None)
        
        action_cols = col_action.columns([1, 1])

        edit_key = f"edit_{row_index}_{row_number}"
        if action_cols[0].button("✏️ Edit", key=edit_key, use_container_width=True):
            st.session_state.admin_edit_product = row._asdict()
            st.session_state.admin_edit_product_index = int(row_index) if row_index is not None else None
            st.session_state.admin_page_mode = "edit_product"
            st.rerun()

        delete_key = f"delete_{row_index}_{row_number}"
        if action_cols[1].button("🗑️ Hapus", key=delete_key, use_container_width=True):
            st.session_state.admin_delete_confirm_index = int(row_index) if row_index is not None else None
            st.session_state.admin_delete_confirm = True

    # Show delete confirmation
    if st.session_state.get("admin_delete_confirm"):
        st.warning("Yakin ingin menghapus produk ini?")
        confirm_cols = st.columns([1, 8, 1])
        with confirm_cols[0]:
            if st.button("Ya, Hapus", key="confirm_delete_yes"):
                delete_index = st.session_state.get("admin_delete_confirm_index")
                if delete_index is not None:
                    full_df = load_dataset(Path(st.session_state.dataset_path))
                    full_df = full_df.drop(delete_index).reset_index(drop=True)
                    save_dataset(full_df, Path(st.session_state.dataset_path))
                    st.session_state.pop("recommender", None)
                    st.success("Produk berhasil dihapus.")
                    st.session_state.admin_delete_confirm = False
                    st.session_state.admin_delete_confirm_index = None
                    st.rerun()
        with confirm_cols[2]:
            if st.button("Batal", key="confirm_delete_no"):
                st.session_state.admin_delete_confirm = False
                st.session_state.admin_delete_confirm_index = None
                st.rerun()

    pagination_cols = st.columns([1, 3, 1])

    with pagination_cols[0]:
        if st.button("◀", key="admin_prev_page", use_container_width=True):
            st.session_state.admin_products_page = max(1, page - 1)
            st.rerun()

    with pagination_cols[1]:
        st.markdown(
            f"<div style='text-align:center'>Halaman {page} dari {total_pages}</div>",
            unsafe_allow_html=True,
        )

    with pagination_cols[2]:
        if st.button("▶", key="admin_next_page", use_container_width=True):
            st.session_state.admin_products_page = min(total_pages, page + 1)
            st.rerun()

def render_product_form(product=None, row_index=None):
    # Back button
    if st.button("← Kembali"):
        st.session_state.admin_page_mode = None
        st.session_state.admin_edit_product = None
        st.session_state.admin_edit_product_index = None
        st.rerun()
    
    form_title = "Edit Produk" if product else "Tambah Produk"
    st.markdown(f"### {form_title}")
    
    with st.form(key="product_form"):
        name = st.text_input("Nama Produk", value=product.get("Name", "") if product else "")
        brand = st.text_input("Brand", value=product.get("Brand", "") if product else "")
        
        # Category dropdown with empty default
        category_options = ["Pilih Kategori"] + PRODUCT_CATEGORIES
        if product and product.get("Type") in PRODUCT_CATEGORIES:
            category_index = category_options.index(product.get("Type"))
        else:
            category_index = 0
        
        category = st.selectbox(
            "Kategori",
            category_options,
            index=category_index,
        )
        
        rating = st.text_input("Rating", value=str(product.get("Rating", "")) if product else "")
        ingredients = st.text_area("Ingredients", value=product.get("Ingredients", "") if product else "")
        link = st.text_input("Link Produk", value=product.get("Link", "") if product else "")

        # Skin type dropdown with empty default
        dataset_path = Path(st.session_state.dataset_path)
        skin_type_options = ["Pilih Tipe Kulit", "All Skin Type", "Dry Skin", "Oily Skin"]
        
        if product and product.get("Type_skin") in skin_type_options:
            skin_type_index = skin_type_options.index(product.get("Type_skin"))
        else:
            skin_type_index = 0
        
        skin_type = st.selectbox(
            "Tipe Kulit",
            skin_type_options,
            index=skin_type_index,
        )
        
        image_url = st.text_input("Link Gambar", value=product.get("Images", "") if product else "")
        
        form_col1, form_col2 = st.columns(2)
        with form_col1:
            submitted = st.form_submit_button("Simpan", use_container_width=True)
        with form_col2:
            cancelled = st.form_submit_button("Batal", use_container_width=True)

        if cancelled:
            st.session_state.admin_page_mode = None
            st.session_state.admin_edit_product = None
            st.session_state.admin_edit_product_index = None
            st.rerun()

        if submitted:
            # Validation
            if not name.strip():
                st.error("Nama produk tidak boleh kosong.")
            elif not brand.strip():
                st.error("Brand tidak boleh kosong.")
            elif category == "Pilih Kategori":
                st.error("Pilih kategori terlebih dahulu.")
            elif skin_type == "Pilih Tipe Kulit":
                st.error("Pilih tipe kulit terlebih dahulu.")
            else:
                product_data = {
                    "Name": name,
                    "Brand": brand,
                    "Type": category,
                    "Rating": rating,
                    "Ingredients": ingredients,
                    "Link": link,
                    "Type_skin": skin_type,
                    "Images": image_url,
                }
                dataset_path = Path(st.session_state.dataset_path)
                full_df = load_dataset(dataset_path)
                
                if product is not None and row_index is not None:
                    for key, value in product_data.items():
                        full_df.at[row_index, key] = value
                    save_dataset(full_df, dataset_path)
                    st.session_state.pop("recommender", None)
                    success_msg = "Produk berhasil diperbarui."
                else:
                    full_df = pd.concat([full_df, pd.DataFrame([product_data])], ignore_index=True)
                    save_dataset(full_df, dataset_path)
                    st.session_state.pop("recommender", None)
                    success_msg = "Produk berhasil ditambahkan."
                
                st.session_state.admin_page_mode = None
                st.session_state.admin_edit_product = None
                st.session_state.admin_edit_product_index = None
                st.success(success_msg)
                st.rerun()


def render_manage_users():
    st.subheader("Kelola User")

    users = [user for user in load_users() if user.get("role", "user") == "user"]
    header_col1, header_col2, header_col3, header_col4, header_col5 = st.columns([1, 3, 4, 2, 2])
    header_cols = st.columns([1, 3, 4, 2, 2])

    header_cols[0].markdown("<div style='text-align:center'><b>No</b></div>", unsafe_allow_html=True)
    header_cols[1].markdown("<div style='text-align:center'><b>Username</b></div>", unsafe_allow_html=True)
    header_cols[2].markdown("<div style='text-align:center'><b>Email</b></div>", unsafe_allow_html=True)
    header_cols[3].markdown("<div style='text-align:center'><b>Role</b></div>", unsafe_allow_html=True)
    header_cols[4].markdown("<div style='text-align:center'><b>Kelola</b></div>", unsafe_allow_html=True)
    st.divider()

    for index, user in enumerate(users, start=1):
        col1, col2, col3, col4, col5 = st.columns([1, 3, 4, 2, 2])
        col1.markdown(
            f"<div style='text-align:center;color:black;font-weight:500'>{index}</div>",
            unsafe_allow_html=True
        )

        col2.markdown(
            f"<div style='text-align:center'>{user['username']}</div>",
            unsafe_allow_html=True
            )

        col3.markdown(
            f"<div style='text-align:center'>{user['email']}</div>",
            unsafe_allow_html=True
        )

        col4.markdown(
            f"<div style='text-align:center'>{user.get('role','user')}</div>",
            unsafe_allow_html=True
        )
        delete_key = f"delete_user_{user['username']}"
        with col5:
            _, center_col, _ = st.columns([1, 2, 1])

        with center_col:
            if st.button("🗑️ Hapus", key=delete_key, use_container_width=True):
                st.session_state.admin_delete_user = True
                st.session_state.admin_delete_username = user["username"]
                st.session_state.admin_delete_email = user["email"]

        # Show delete confirmation
        if st.session_state.get("admin_delete_user"):
            st.warning(
                f"Yakin ingin menghapus user **{st.session_state.admin_delete_username}**?"
            )

            confirm_cols = st.columns([1, 8, 1])

            with confirm_cols[0]:
                if st.button("Ya, Hapus", key="confirm_delete_user_yes"):

                    success, message = delete_user(
                        st.session_state.admin_delete_username
                    )

                    if success:
                        st.success(
                            f"User {st.session_state.admin_delete_username} berhasil dihapus."
                        )
                        st.session_state.admin_delete_user = False
                        st.session_state.admin_delete_username = None
                        st.session_state.admin_delete_email = None
                        st.rerun()
                    else:
                        st.error(message)

            with confirm_cols[2]:
                if st.button("Batal", key="confirm_delete_user_no"):
                    st.session_state.admin_delete_user = False
                    st.session_state.admin_delete_username = None
                    st.session_state.admin_delete_email = None

                    st.rerun()
