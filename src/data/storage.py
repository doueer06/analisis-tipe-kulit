import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
USER_FILE = BASE_DIR / "users.json"
HISTORY_FILE = BASE_DIR / "history.json"
PRODUCT_FILE = BASE_DIR / "products.json"


def ensure_json_file(path):
    if not path.exists():
        path.write_text("[]", encoding="utf-8")


def ensure_storage_files():
    for path in (USER_FILE, HISTORY_FILE, PRODUCT_FILE):
        ensure_json_file(path)

    users = load_users()
    if not any(user.get("role") == "admin" for user in users):
        users.insert(0, {
            "username": "admin",
            "email": "admin@example.com",
            "password": "admin123",
            "phone": "",
            "role": "admin",
            "created_at": datetime.now().isoformat(),
        })
        save_users(users)


def load_users():
    ensure_json_file(USER_FILE)
    with USER_FILE.open("r", encoding="utf-8") as file:
        users = json.load(file)
    for user in users:
        user.setdefault("role", "user")
        user.setdefault("name", "")
        user.setdefault("phone", "")
    return users


def save_users(users):
    with USER_FILE.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=2)


def load_history():
    ensure_json_file(HISTORY_FILE)
    with HISTORY_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_history(history):
    with HISTORY_FILE.open("w", encoding="utf-8") as file:
        json.dump(history, file, indent=2)


def load_products():
    ensure_json_file(PRODUCT_FILE)
    with PRODUCT_FILE.open("r", encoding="utf-8") as file:
        return json.load(file)


def save_products(products):
    with PRODUCT_FILE.open("w", encoding="utf-8") as file:
        json.dump(products, file, indent=2)


def get_next_product_id(products):
    if not products:
        return "1"
    try:
        return str(max(int(product.get("id", 0)) for product in products) + 1)
    except ValueError:
        return str(len(products) + 1)


def register_user(username, email, password, name=""):
    users = load_users()
    if any(user["username"] == username for user in users):
        return False, "Username sudah digunakan."
    if any(user["email"] == email for user in users):
        return False, "Email sudah terdaftar."
    new_user = {
        "username": username,
        "name": name,
        "email": email,
        "phone": "",
        "password": password,
        "role": "user",
        "created_at": datetime.now().isoformat(),
    }
    users.append(new_user)
    save_users(users)
    return True, "Akun berhasil dibuat."


def authenticate_user(username, password):
    users = load_users()
    for user in users:
        if user["username"] == username and user["password"] == password:
            user.setdefault("role", "user")
            user.setdefault("name", "")
            user.setdefault("phone", "")
            return True, user
    return False, None


def change_password(old_password, new_password):
    try:
        import streamlit as st

        current = st.session_state.get("user")
    except Exception:
        current = None

    if not current or current.get("password") != old_password:
        return False, "Password lama tidak sesuai.", None

    success, message, updated_user = update_user(
        current["username"],
        {
            "username": current["username"],
            "name": current.get("name", ""),
            "email": current.get("email", ""),
            "phone": current.get("phone", ""),
            "password": new_password,
        },
    )
    return success, message, updated_user


def logout_user():
    return None


def delete_user(username):
    users = load_users()
    remaining = [user for user in users if user.get("username") != username]
    if len(remaining) == len(users):
        return False, "User tidak ditemukan."
    save_users(remaining)
    return True, "User berhasil dihapus."


def update_user(original_username, new_data):
    users = load_users()

    for user in users:

        if user["username"] == original_username:

            if (
                new_data["username"] != original_username
                and any(
                    u["username"] == new_data["username"]
                    for u in users
                )
            ):
                return False, "Username sudah digunakan."

            if (
                new_data["email"] != user["email"]
                and any(
                    u["email"] == new_data["email"]
                    for u in users
                )
            ):
                return False, "Email sudah terdaftar."

            # Simpan username lama
            old_username = user["username"]

            # Update data user
            user["username"] = new_data["username"]
            user["email"] = new_data["email"]
            user["name"] = new_data.get(
                "name",
                user.get("name", "")
            )
            user["phone"] = new_data.get(
                "phone",
                user.get("phone", "")
            )

            if new_data.get("password"):
                user["password"] = new_data["password"]

            save_users(users)

            # ==================================================
            # UPDATE USERNAME DI HISTORY
            # ==================================================

            if old_username != user["username"]:

                history = load_history()

                for entry in history:

                    if entry.get("username") == old_username:
                        entry["username"] = user["username"]

                save_history(history)

            return True, "Profil berhasil diperbarui.", user

    return False, "User tidak ditemukan.", None


def add_history(
    username,
    skin_type,
    answers,
    recommendations,
    characteristic=""
):

    history = load_history()

    entry = {
        "username": username,
        "timestamp": datetime.now().isoformat(),
        "skin_type": skin_type,
        "characteristic": characteristic,
        "answers": answers,

        # Simpan data produk lengkap
        "recommendations": [
            rec.to_dict()
            if hasattr(rec, "to_dict")
            else dict(rec)
            for rec in recommendations
        ],
    }

    history.append(entry)

    save_history(history)


def load_history_by_user(username):
    history = load_history()
    return [entry for entry in history if entry.get("username") == username]


def add_product(product_data):
    products = load_products()
    product_data["id"] = get_next_product_id(products)
    products.append(product_data)
    save_products(products)
    return product_data


def update_product(product_id, product_data):
    products = load_products()
    for index, product in enumerate(products):
        if str(product.get("id")) == str(product_id):
            product_data["id"] = str(product_id)
            products[index] = product_data
            save_products(products)
            return True
    return False


def delete_product(product_id):
    products = load_products()
    products = [product for product in products if str(product.get("id")) != str(product_id)]
    save_products(products)


def load_history_by_skin_type(skin_type):
    history = load_history()
    if skin_type == "Semua":
        return history
    return [entry for entry in history if entry.get("skin_type") == skin_type]


# ==========================================================
# SUPABASE BACKEND
# ==========================================================

from src.data.supabase_client import is_supabase_configured


def using_supabase():
    return is_supabase_configured()


if is_supabase_configured():
    from src.data.storage_supabase import (
        add_history,
        add_product,
        authenticate_user,
        change_password,
        delete_product,
        delete_user,
        ensure_storage_files,
        load_history,
        load_history_by_skin_type,
        load_history_by_user,
        load_products,
        load_users,
        logout_user,
        register_user,
        save_users,
        update_product,
        update_user,
    )
