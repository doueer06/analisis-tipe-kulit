import os


def _read_setting(name):
    value = os.getenv(name)
    if value:
        return value

    try:
        import streamlit as st

        if name in st.secrets:
            return str(st.secrets[name])

        if "supabase" in st.secrets and name in st.secrets["supabase"]:
            return str(st.secrets["supabase"][name])
    except Exception:
        pass

    return None


def get_supabase_url():
    return _read_setting("SUPABASE_URL")


def get_supabase_anon_key():
    return (
        _read_setting("SUPABASE_ANON_KEY")
        or _read_setting("SUPABASE_PUBLISHABLE_KEY")
    )


def get_supabase_secret_key():
    return (
        _read_setting("SUPABASE_SECRET_KEY")
        or _read_setting("SUPABASE_SERVICE_ROLE_KEY")
    )


def is_supabase_configured():
    return bool(get_supabase_url() and get_supabase_anon_key())


def _create_client(key):
    try:
        from supabase import create_client
    except ImportError as exc:
        raise RuntimeError(
            "Dependency Supabase belum terpasang. Jalankan "
            "'python -m pip install -r requirements.txt'."
        ) from exc

    url = get_supabase_url()
    if not url or not key:
        raise RuntimeError("Konfigurasi Supabase belum lengkap.")

    return create_client(url, key)


def get_service_client():
    secret_key = get_supabase_secret_key()
    if not secret_key:
        raise RuntimeError(
            "SUPABASE_SECRET_KEY diperlukan untuk migrasi atau operasi admin."
        )
    return _create_client(secret_key)


def get_supabase_client(authenticated=True):
    client = _create_client(get_supabase_anon_key())

    if not authenticated:
        return client

    try:
        import streamlit as st

        user = st.session_state.get("user")
        access_token = user.get("_access_token") if user else None
        refresh_token = user.get("_refresh_token") if user else None

        if access_token and refresh_token:
            response = client.auth.set_session(access_token, refresh_token)

            if response.session:
                user["_access_token"] = response.session.access_token
                user["_refresh_token"] = response.session.refresh_token
    except Exception:
        # Query publik (misalnya daftar produk) tetap dapat berjalan dengan
        # anon key ketika belum ada sesi pengguna.
        pass

    return client
