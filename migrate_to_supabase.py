"""One-time, idempotent migration from the local JSON/CSV files to Supabase."""

import argparse
import ast
import hashlib
import json
import math
from pathlib import Path
from zoneinfo import ZoneInfo
from datetime import datetime

import pandas as pd

from src.data.supabase_client import get_service_client


ROOT = Path(__file__).resolve().parent
DATASET_PATH = ROOT / "dataset" / "Clean_dataset_preprocessed.csv"
USERS_PATH = ROOT / "src" / "data" / "users.json"
HISTORY_PATH = ROOT / "src" / "data" / "history.json"
JAKARTA = ZoneInfo("Asia/Jakarta")

# Riwayat lama masih menyimpan username sebelum akun Pear diubah menjadi
# "pearmelon". Alias ini menjaga seluruh riwayat tetap terhubung ke akunnya.
LEGACY_USERNAME_ALIASES = {
    "pear": "pearmelon",
}


def clean_json(value):
    if value is None:
        return None
    if isinstance(value, float) and math.isnan(value):
        return None
    if isinstance(value, dict):
        return {str(key): clean_json(item) for key, item in value.items()}
    if isinstance(value, (list, tuple)):
        return [clean_json(item) for item in value]
    if hasattr(value, "item"):
        return clean_json(value.item())
    return value


def parse_skin_list(value):
    if isinstance(value, list):
        return value
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return []
    try:
        parsed = ast.literal_eval(str(value))
        return parsed if isinstance(parsed, list) else []
    except (ValueError, SyntaxError):
        return []


def safe_text(value):
    if value is None or (isinstance(value, float) and math.isnan(value)):
        return ""
    return str(value)


def product_source_key(row):
    raw = "|".join(
        safe_text(row.get(column)).strip().lower()
        for column in ("Brand", "Name", "Link")
    )
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def product_payload(row):
    total_reviewers = pd.to_numeric(row.get("Total Reviewers"), errors="coerce")
    rating = pd.to_numeric(row.get("Rating"), errors="coerce")

    return {
        "source_key": product_source_key(row),
        "type": safe_text(row.get("Type")),
        "name": safe_text(row.get("Name")),
        "brand": safe_text(row.get("Brand")),
        "rating": float(rating) if pd.notna(rating) else 0,
        "total_reviewers": int(total_reviewers) if pd.notna(total_reviewers) else 0,
        "link": safe_text(row.get("Link")),
        "ingredients": safe_text(row.get("Ingredients")),
        "type_skin": safe_text(row.get("Type_skin")),
        "images": safe_text(row.get("Images")),
        "description": safe_text(row.get("Description")),
        "skin_list": parse_skin_list(row.get("skin_list")),
        "document": safe_text(row.get("document")),
        "clean_document": safe_text(row.get("clean_document")),
    }


def migrate_products(client):
    dataframe = pd.read_csv(DATASET_PATH, encoding="utf-8-sig")
    payload = [product_payload(row) for row in dataframe.to_dict("records")]

    for start in range(0, len(payload), 200):
        client.table("products").upsert(
            payload[start:start + 200],
            on_conflict="source_key",
        ).execute()

    print(f"Products migrated: {len(payload)}")


def list_auth_users(client):
    users = []
    page = 1

    while True:
        response = client.auth.admin.list_users(page=page, per_page=1000)
        batch = list(response)
        users.extend(batch)
        if len(batch) < 1000:
            break
        page += 1

    return users


def migrate_users(client):
    legacy_users = json.loads(USERS_PATH.read_text(encoding="utf-8"))
    auth_users = list_auth_users(client)
    by_email = {
        user.email.lower(): user
        for user in auth_users
        if getattr(user, "email", None)
    }

    migrated = 0
    for legacy in legacy_users:
        email = legacy["email"].strip().lower()
        auth_user = by_email.get(email)

        if auth_user is None:
            response = client.auth.admin.create_user({
                "email": email,
                "password": legacy["password"],
                "email_confirm": True,
                "user_metadata": {
                    "username": legacy["username"],
                    "name": legacy.get("name", ""),
                },
            })
            auth_user = response.user
            by_email[email] = auth_user

        client.table("profiles").upsert({
            "id": str(auth_user.id),
            "username": legacy["username"],
            "email": email,
            "full_name": legacy.get("name", ""),
            "phone": legacy.get("phone", ""),
            "role": legacy.get("role", "user"),
            "created_at": legacy.get("created_at") or datetime.now(JAKARTA).isoformat(),
        }, on_conflict="id").execute()
        migrated += 1

    print(f"Users migrated: {migrated}")


def normalize_timestamp(value):
    timestamp = datetime.fromisoformat(value)
    if timestamp.tzinfo is None:
        timestamp = timestamp.replace(tzinfo=JAKARTA)
    return timestamp.isoformat()


def migrate_history(client):
    history = json.loads(HISTORY_PATH.read_text(encoding="utf-8"))
    profiles = client.table("profiles").select("id,username").execute().data
    user_ids = {profile["username"]: profile["id"] for profile in profiles}

    payload = []
    skipped = 0
    remapped = 0
    for entry in history:
        legacy_username = entry.get("username")
        username = LEGACY_USERNAME_ALIASES.get(
            legacy_username,
            legacy_username,
        )
        if username != legacy_username:
            remapped += 1
        user_id = user_ids.get(username)
        if not user_id:
            skipped += 1
            continue

        timestamp = normalize_timestamp(entry["timestamp"])
        legacy_raw = f"{legacy_username}|{timestamp}"
        legacy_key = hashlib.sha256(legacy_raw.encode("utf-8")).hexdigest()

        payload.append({
            "legacy_key": legacy_key,
            "user_id": user_id,
            "analyzed_at": timestamp,
            "skin_type": entry.get("skin_type", ""),
            "characteristic": entry.get("characteristic", ""),
            "answers": clean_json(entry.get("answers", {})),
            "recommendations": clean_json(entry.get("recommendations", [])),
        })

    for start in range(0, len(payload), 100):
        client.table("analysis_history").upsert(
            payload[start:start + 100],
            on_conflict="legacy_key",
        ).execute()

    print(
        f"History migrated: {len(payload)}; remapped: {remapped}; "
        f"skipped: {skipped}"
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--include-users",
        action="store_true",
        help="Create Supabase Auth users using the current local passwords.",
    )
    parser.add_argument(
        "--include-history",
        action="store_true",
        help="Migrate history after user profiles exist.",
    )
    args = parser.parse_args()

    client = get_service_client()
    migrate_products(client)

    if args.include_users:
        migrate_users(client)

    if args.include_history:
        migrate_history(client)


if __name__ == "__main__":
    main()
