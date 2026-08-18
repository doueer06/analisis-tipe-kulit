import re
import streamlit as st

from src.data.storage import change_password, update_user
from src.pages.history import render_history


EMAIL_REGEX = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def is_valid_email(email):
    return bool(EMAIL_REGEX.match(email))


def render_profile():

    if not st.session_state.user:
        st.warning(
            "Silakan login terlebih dahulu untuk melihat profil."
        )
        return

    user = st.session_state.user

    # ==========================================================
    # HALAMAN DETAIL RIWAYAT
    # ==========================================================

    if st.session_state.get("history_page_mode") == "detail":
        render_history()
        return

    # ==========================================================
    # HALAMAN EDIT PROFIL
    # ==========================================================

    if st.session_state.get("profile_page_mode") == "edit":

        if st.button("← Kembali"):
            st.session_state.profile_page_mode = None
            st.rerun()

        st.title("Edit Profil")

        with st.form(key="edit_profile_form"):

            username = st.text_input(
                "Username",
                value=user.get("username", "")
            )

            name = st.text_input(
                "Nama",
                value=user.get("name", "")
            )

            email = st.text_input(
                "Email",
                value=user.get("email", "")
            )

            phone = st.text_input(
                "Nomor HP",
                value=user.get("phone", "")
            )

            submitted = st.form_submit_button("Simpan")

        if submitted:

            username = username.strip()
            name = name.strip()
            email = email.strip()
            phone = phone.strip()

            if not username or not name or not email or not phone:

                st.error("Semua field wajib diisi.")

            elif not is_valid_email(email):

                st.error("Format email tidak valid.")

            elif not phone.isdigit():

                st.error("Nomor HP hanya boleh berisi angka.")

            else:

                success, message, updated_user = update_user(
                    user["username"],
                    {
                        "username": username,
                        "name": name,
                        "email": email,
                        "phone": phone,
                    },
                )

                if success:

                    st.session_state.user = updated_user
                    st.session_state.profile_page_mode = None

                    st.success(
                        "Profil berhasil diperbarui."
                    )

                    st.rerun()

                else:

                    st.error(message)

        return


    # ==========================================================
    # HALAMAN UBAH PASSWORD
    # ==========================================================

    if st.session_state.get("profile_page_mode") == "password":

        if st.button("← Kembali"):
            st.session_state.profile_page_mode = None
            st.rerun()

        st.title("Ubah Password")

        with st.form(key="change_password_form"):

            old_password = st.text_input(
                "Password Lama",
                type="password"
            )

            new_password = st.text_input(
                "Password Baru",
                type="password"
            )

            confirm_password = st.text_input(
                "Konfirmasi Password",
                type="password"
            )

            submitted = st.form_submit_button(
                "Simpan Password"
            )

        if submitted:

            if (
                not old_password
                or not new_password
                or not confirm_password
            ):

                st.error("Semua field wajib diisi.")

            elif len(new_password) < 8:

                st.error(
                    "Password baru harus minimal 8 karakter."
                )

            elif new_password != confirm_password:

                st.error(
                    "Password baru dan konfirmasi tidak sama."
                )

            else:

                success, message, updated_user = change_password(
                    old_password,
                    new_password,
                )

                if success:

                    st.session_state.user = updated_user
                    st.session_state.profile_page_mode = None

                    st.success(
                        "Password berhasil diperbarui."
                    )

                    st.rerun()

                else:

                    st.error(message)

        return


    # ==========================================================
    # MULAI PROFIL NORMAL
    # ==========================================================

    st.markdown("<div style='margin-top: 150px;'></div>", unsafe_allow_html=True)

    st.title("👤 Profil")

    # ==========================================================
    # CARD PROFIL
    # ==========================================================
    # ==========================================================
    # CARD PROFIL
    # ==========================================================

    st.markdown(
        """
        <style>
        .profile-card {
            background: #ffffff;
            border: 1px solid #E5E7EB;
            border-radius: 16px;
            padding: 28px;
            margin-bottom: 20px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.06);
        }

        .profile-card-title {
            font-size: 24px;
            font-weight: 700;
            color: #47568C;
            margin-bottom: 24px;
        }

        .profile-grid {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 22px;
        }

        .profile-label {
            font-size: 13px;
            color: #777777;
            margin-bottom: 5px;
        }

        .profile-value {
            font-size: 17px;
            font-weight: 600;
            color: #343744;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

    name = user.get("name", "") or "-"
    username = user.get("username", "") or "-"
    email = user.get("email", "") or "-"
    phone = user.get("phone", "") or "-"

    st.markdown(
        f"""<div class="profile-card">

<div class="profile-card-title">
👤 Profil Pengguna
</div>

<div class="profile-grid">

<div>
<div class="profile-label">Nama</div>
<div class="profile-value">{name}</div>
</div>

<div>
<div class="profile-label">Username</div>
<div class="profile-value">{username}</div>
</div>

<div>
<div class="profile-label">Email</div>
<div class="profile-value">{email}</div>
</div>

<div>
<div class="profile-label">Nomor HP</div>
<div class="profile-value">{phone}</div>
</div>

</div>

</div>""",
        unsafe_allow_html=True
    )

    # ==========================================================
    # TOMBOL AKUN
    # ==========================================================

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "Edit Profil",
            use_container_width=True
        ):

            st.session_state.profile_page_mode = "edit"
            st.rerun()

    with col2:

        if st.button(
            "Ubah Password",
            use_container_width=True
        ):

            st.session_state.profile_page_mode = "password"
            st.rerun()

    st.markdown("<div style='margin-top: 100px;'></div>", unsafe_allow_html=True)

    render_history()
    
