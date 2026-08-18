from datetime import datetime, timezone

from src.data.supabase_client import (
    get_service_client,
    get_supabase_client,
)


def _session_user():
    try:
        import streamlit as st

        return st.session_state.get("user")
    except Exception:
        return None


def _profile_to_user(profile, session=None):
    user = {
        "id": profile.get("id"),
        "username": profile.get("username", ""),
        "email": profile.get("email", ""),
        "name": profile.get("full_name", ""),
        "phone": profile.get("phone", ""),
        "role": profile.get("role", "user"),
        "created_at": profile.get("created_at"),
    }

    if session:
        user["_access_token"] = session.access_token
        user["_refresh_token"] = session.refresh_token

    return user


def _history_from_row(row, username=""):
    related_profile = row.get("profiles") or {}
    return {
        "id": row.get("id"),
        "username": username or related_profile.get("username", ""),
        "timestamp": row.get("analyzed_at"),
        "skin_type": row.get("skin_type", ""),
        "characteristic": row.get("characteristic", ""),
        "answers": row.get("answers") or {},
        "recommendations": row.get("recommendations") or [],
    }


def ensure_storage_files():
    # Schema dibuat melalui supabase_schema.sql, bukan saat aplikasi berjalan.
    return None


def load_users():
    response = (
        get_supabase_client()
        .table("profiles")
        .select("id,username,email,full_name,phone,role,created_at")
        .order("created_at")
        .execute()
    )
    current = _session_user()
    users = []

    for profile in response.data or []:
        user = _profile_to_user(profile)
        if current and current.get("id") == user["id"]:
            user["_access_token"] = current.get("_access_token")
            user["_refresh_token"] = current.get("_refresh_token")
        users.append(user)

    return users


def save_users(users):
    raise RuntimeError(
        "save_users tidak digunakan pada mode Supabase. "
        "Gunakan update_user atau delete_user."
    )


def register_user(username, email, password, name=""):
    try:
        client = get_supabase_client(authenticated=False)
        response = client.auth.sign_up({
            "email": email,
            "password": password,
            "options": {
                "data": {
                    "username": username,
                    "name": name,
                }
            },
        })

        if not response.user:
            return False, "Pendaftaran gagal. Silakan coba kembali."

        if response.session:
            return True, "Akun berhasil dibuat. Silakan masuk."

        return True, "Akun dibuat. Silakan periksa email untuk konfirmasi."
    except Exception as exc:
        message = str(exc).lower()
        if "already" in message or "registered" in message:
            return False, "Email atau username sudah terdaftar."
        if "duplicate" in message or "unique" in message:
            return False, "Username sudah digunakan."
        return False, f"Pendaftaran gagal: {exc}"


def _email_for_login(identifier):
    if "@" in identifier:
        return identifier

    try:
        response = (
            get_service_client()
            .table("profiles")
            .select("email")
            .eq("username", identifier)
            .limit(1)
            .execute()
        )
        if response.data:
            return response.data[0]["email"]
    except Exception:
        pass

    return identifier


def authenticate_user(username, password):
    try:
        client = get_supabase_client(authenticated=False)
        response = client.auth.sign_in_with_password({
            "email": _email_for_login(username),
            "password": password,
        })

        if not response.user or not response.session:
            return False, None

        profile_response = (
            client.table("profiles")
            .select("id,username,email,full_name,phone,role,created_at")
            .eq("id", str(response.user.id))
            .single()
            .execute()
        )

        profile = profile_response.data or {
            "id": str(response.user.id),
            "username": response.user.user_metadata.get("username", ""),
            "email": response.user.email,
            "full_name": response.user.user_metadata.get("name", ""),
            "phone": "",
            "role": "user",
        }
        return True, _profile_to_user(profile, response.session)
    except Exception:
        return False, None


def update_user(original_username, new_data):
    current = _session_user()
    if not current or not current.get("id"):
        return False, "Sesi pengguna tidak ditemukan.", None

    try:
        client = get_supabase_client()
        old_email = current.get("email", "")
        new_email = new_data.get("email", old_email)

        email_change_pending = False
        if new_email and new_email != old_email:
            auth_response = client.auth.update_user({"email": new_email})
            active_email = (
                auth_response.user.email
                if auth_response.user and auth_response.user.email
                else old_email
            )
            email_change_pending = active_email.lower() != new_email.lower()

        profile_payload = {
            "username": new_data.get("username", original_username),
            "full_name": new_data.get("name", current.get("name", "")),
            "phone": new_data.get("phone", current.get("phone", "")),
        }
        response = (
            client.table("profiles")
            .update(profile_payload)
            .eq("id", current["id"])
            .execute()
        )
        profile = response.data[0] if response.data else {
            **profile_payload,
            "id": current["id"],
            "email": current.get("email", ""),
            "role": current.get("role", "user"),
            "created_at": current.get("created_at"),
        }
        updated_user = _profile_to_user(profile)
        updated_user["_access_token"] = current.get("_access_token")
        updated_user["_refresh_token"] = current.get("_refresh_token")
        message = "Profil berhasil diperbarui."
        if email_change_pending:
            message += " Periksa email baru untuk menyelesaikan perubahan email."
        return True, message, updated_user
    except Exception as exc:
        message = str(exc).lower()
        if "duplicate" in message or "unique" in message:
            return False, "Username atau email sudah digunakan.", None
        return False, f"Profil gagal diperbarui: {exc}", None


def change_password(old_password, new_password):
    current = _session_user()
    if not current:
        return False, "Sesi pengguna tidak ditemukan.", None

    try:
        verification_client = get_supabase_client(authenticated=False)
        verified = verification_client.auth.sign_in_with_password({
            "email": current["email"],
            "password": old_password,
        })
        if not verified.session:
            return False, "Password lama tidak sesuai.", None

        updated = verification_client.auth.update_user({"password": new_password})
        if not updated.user:
            return False, "Password gagal diperbarui.", None

        current["_access_token"] = verified.session.access_token
        current["_refresh_token"] = verified.session.refresh_token
        return True, "Password berhasil diperbarui.", current
    except Exception:
        return False, "Password lama tidak sesuai.", None


def logout_user():
    try:
        get_supabase_client().auth.sign_out()
    except Exception:
        pass


def delete_user(username):
    try:
        service = get_service_client()
        response = (
            service.table("profiles")
            .select("id")
            .eq("username", username)
            .limit(1)
            .execute()
        )
        if not response.data:
            return False, "User tidak ditemukan."
        service.auth.admin.delete_user(response.data[0]["id"])
        return True, "User berhasil dihapus."
    except Exception as exc:
        return False, f"User gagal dihapus: {exc}"


def add_history(
    username,
    skin_type,
    answers,
    recommendations,
    characteristic="",
):
    current = _session_user()
    if not current or not current.get("id"):
        raise RuntimeError("Sesi pengguna tidak ditemukan.")

    payload = {
        "user_id": current["id"],
        "analyzed_at": datetime.now(timezone.utc).isoformat(),
        "skin_type": skin_type,
        "characteristic": characteristic,
        "answers": answers,
        "recommendations": [
            rec.to_dict() if hasattr(rec, "to_dict") else dict(rec)
            for rec in recommendations
        ],
    }
    get_supabase_client().table("analysis_history").insert(payload).execute()


def load_history():
    response = (
        get_supabase_client()
        .table("analysis_history")
        .select(
            "id,user_id,analyzed_at,skin_type,characteristic,answers,"
            "recommendations,profiles(username)"
        )
        .order("analyzed_at", desc=True)
        .execute()
    )
    return [_history_from_row(row) for row in response.data or []]


def load_history_by_user(username):
    current = _session_user()
    if current and current.get("username") == username:
        user_id = current.get("id")
    else:
        profile_response = (
            get_supabase_client()
            .table("profiles")
            .select("id")
            .eq("username", username)
            .limit(1)
            .execute()
        )
        user_id = profile_response.data[0]["id"] if profile_response.data else None

    if not user_id:
        return []

    response = (
        get_supabase_client()
        .table("analysis_history")
        .select("id,analyzed_at,skin_type,characteristic,answers,recommendations")
        .eq("user_id", user_id)
        .order("analyzed_at", desc=True)
        .execute()
    )
    return [
        _history_from_row(row, username=username)
        for row in response.data or []
    ]


def load_history_by_skin_type(skin_type):
    query = (
        get_supabase_client()
        .table("analysis_history")
        .select(
            "id,analyzed_at,skin_type,characteristic,answers,"
            "recommendations,profiles(username)"
        )
        .order("analyzed_at", desc=True)
    )
    if skin_type != "Semua":
        query = query.eq("skin_type", skin_type)
    response = query.execute()
    return [_history_from_row(row) for row in response.data or []]


def load_products():
    response = get_supabase_client().table("products").select("*").execute()
    return response.data or []


def add_product(product_data):
    response = (
        get_supabase_client()
        .table("products")
        .insert(product_data)
        .execute()
    )
    return response.data[0]


def update_product(product_id, product_data):
    response = (
        get_supabase_client()
        .table("products")
        .update(product_data)
        .eq("id", product_id)
        .execute()
    )
    return bool(response.data)


def delete_product(product_id):
    get_supabase_client().table("products").delete().eq("id", product_id).execute()
