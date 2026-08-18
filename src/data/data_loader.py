import ast
import hashlib

import pandas as pd
from pathlib import Path

from src.data.supabase_client import (
    get_supabase_client,
    is_supabase_configured,
)


# ==========================================================
# KOLOM YANG WAJIB ADA
# ==========================================================

REQUIRED_COLUMNS = [
    "Brand",
    "Name",
    "Type",
    "Type_skin",
    "Description",
    "Ingredients",
    "Rating",
    "skin_list",
    "clean_document",
]


DB_TO_DATASET_COLUMNS = {
    "id": "_db_id",
    "type": "Type",
    "name": "Name",
    "brand": "Brand",
    "rating": "Rating",
    "total_reviewers": "Total Reviewers",
    "link": "Link",
    "ingredients": "Ingredients",
    "type_skin": "Type_skin",
    "images": "Images",
    "description": "Description",
    "skin_list": "skin_list",
    "document": "document",
    "clean_document": "clean_document",
}


def _safe_text(value):
    if value is None:
        return ""
    try:
        if pd.isna(value):
            return ""
    except (TypeError, ValueError):
        pass
    return str(value)


def _skin_list_value(value):
    if isinstance(value, list):
        return value
    if value is None:
        return []
    try:
        parsed = ast.literal_eval(str(value))
        return parsed if isinstance(parsed, list) else []
    except (ValueError, SyntaxError):
        return []


def _product_source_key(record):
    raw = "|".join(
        _safe_text(record.get(column)).strip().lower()
        for column in ("Brand", "Name", "Link")
    )
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _database_product_payload(record):
    rating = pd.to_numeric(record.get("Rating"), errors="coerce")
    reviewers = pd.to_numeric(record.get("Total Reviewers"), errors="coerce")
    payload = {
        "source_key": _product_source_key(record),
        "type": _safe_text(record.get("Type")),
        "name": _safe_text(record.get("Name")),
        "brand": _safe_text(record.get("Brand")),
        "rating": float(rating) if pd.notna(rating) else 0,
        "total_reviewers": int(reviewers) if pd.notna(reviewers) else 0,
        "link": _safe_text(record.get("Link")),
        "ingredients": _safe_text(record.get("Ingredients")),
        "type_skin": _safe_text(record.get("Type_skin")),
        "images": _safe_text(record.get("Images")),
        "description": _safe_text(record.get("Description")),
        "skin_list": _skin_list_value(record.get("skin_list")),
        "document": _safe_text(record.get("document")),
        "clean_document": _safe_text(record.get("clean_document")),
    }

    database_id = record.get("_db_id")
    if database_id is not None and pd.notna(database_id):
        payload["id"] = int(database_id)

    return payload


def _load_supabase_dataset():
    client = get_supabase_client()
    rows = []
    page_size = 1000
    start = 0

    while True:
        response = (
            client.table("products")
            .select("*")
            .order("id")
            .range(start, start + page_size - 1)
            .execute()
        )
        batch = response.data or []
        rows.extend(batch)
        if len(batch) < page_size:
            break
        start += page_size

    records = []
    for row in rows:
        record = {
            dataset_column: row.get(database_column)
            for database_column, dataset_column in DB_TO_DATASET_COLUMNS.items()
        }
        record["skin_list"] = repr(record.get("skin_list") or [])
        records.append(record)

    dataframe = pd.DataFrame(
        records,
        columns=list(DB_TO_DATASET_COLUMNS.values()),
    )
    validate_dataset(dataframe)
    dataframe = fill_missing_value(dataframe)
    return dataframe.sort_values(
        by="Rating",
        ascending=False,
    ).reset_index(drop=True)


def _save_supabase_dataset(dataframe):
    client = get_supabase_client()
    existing_rows = []
    start = 0

    while True:
        response = (
            client.table("products")
            .select("id")
            .order("id")
            .range(start, start + 999)
            .execute()
        )
        batch = response.data or []
        existing_rows.extend(batch)
        if len(batch) < 1000:
            break
        start += 1000

    existing_ids = {int(row["id"]) for row in existing_rows}
    payload = [
        _database_product_payload(record)
        for record in dataframe.to_dict("records")
    ]
    retained_ids = {
        int(row["id"])
        for row in payload
        if row.get("id") is not None
    }

    existing_payload = [row for row in payload if row.get("id") is not None]
    new_payload = [row for row in payload if row.get("id") is None]

    for start in range(0, len(existing_payload), 200):
        client.table("products").upsert(
            existing_payload[start:start + 200],
            on_conflict="id",
        ).execute()

    for start in range(0, len(new_payload), 200):
        client.table("products").insert(
            new_payload[start:start + 200]
        ).execute()

    deleted_ids = sorted(existing_ids - retained_ids)
    for start in range(0, len(deleted_ids), 200):
        client.table("products").delete().in_(
            "id",
            deleted_ids[start:start + 200],
        ).execute()


# ==========================================================
# VALIDASI DATASET
# ==========================================================

def validate_dataset(df):
    """
    Mengecek apakah kolom penting tersedia.
    """

    missing_columns = [
        col
        for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Dataset tidak memiliki kolom berikut:\n"
            f"{missing_columns}"
        )

    return True


# ==========================================================
# MEMBERSIHKAN NILAI KOSONG
# ==========================================================

def fill_missing_value(df):
    """
    Mengisi nilai kosong pada kolom dataset.
    """

    df = df.copy()

    text_columns = [
        "Brand",
        "Name",
        "Type",
        "Type_skin",
        "Description",
        "Ingredients",
        "clean_document",
    ]

    for col in text_columns:

        if col in df.columns:
            df[col] = (
                df[col]
                .fillna("")
                .astype(str)
            )

    # Rating
    if "Rating" in df.columns:

        df["Rating"] = pd.to_numeric(
            df["Rating"],
            errors="coerce"
        ).fillna(0)

    # Total Reviewers
    if "Total Reviewers" in df.columns:

        df["Total Reviewers"] = pd.to_numeric(
            df["Total Reviewers"],
            errors="coerce"
        ).fillna(0)

    # Link
    if "Link" in df.columns:

        df["Link"] = (
            df["Link"]
            .fillna("")
            .astype(str)
        )

    # Images
    if "Images" in df.columns:

        df["Images"] = (
            df["Images"]
            .fillna("")
            .astype(str)
        )

    return df


# ==========================================================
# LOAD DATASET
# ==========================================================

def load_dataset(csv_path):
    """
    Membaca Clean_dataset_preprocessed.csv.

    Preprocessing Sastrawi TIDAK dilakukan di sini.
    Dataset sudah diproses sebelumnya melalui Google Colab.
    """

    if is_supabase_configured():
        return _load_supabase_dataset()

    csv_path = Path(csv_path)

    # ------------------------------------------------------
    # CEK FILE
    # ------------------------------------------------------

    if not csv_path.exists():

        raise FileNotFoundError(
            f"Dataset tidak ditemukan:\n{csv_path}"
        )

    # ------------------------------------------------------
    # BACA CSV
    # ------------------------------------------------------

    try:

        df = pd.read_csv(
            csv_path,
            encoding="utf-8-sig"
        )

    except UnicodeDecodeError:

        df = pd.read_csv(
            csv_path,
            encoding="latin-1"
        )

    # ------------------------------------------------------
    # VALIDASI
    # ------------------------------------------------------

    validate_dataset(df)

    # ------------------------------------------------------
    # FILL MISSING VALUE
    # ------------------------------------------------------

    df = fill_missing_value(df)

    # ------------------------------------------------------
    # URUTKAN BERDASARKAN RATING
    # ------------------------------------------------------

    if "Rating" in df.columns:

        df = df.sort_values(
            by="Rating",
            ascending=False
        ).reset_index(drop=True)

    return df


# ==========================================================
# INFORMASI DATASET
# ==========================================================

def dataset_info(df):
    """
    Menghasilkan informasi dasar dataset.
    """

    return {

        "Jumlah Produk":
            len(df),

        "Jumlah Brand":
            df["Brand"].nunique(),

        "Jumlah Kategori":
            df["Type"].nunique(),

        "Jumlah Tipe Kulit":
            df["Type_skin"].nunique(),

        "Rating Tertinggi":
            df["Rating"].max(),

        "Rating Terendah":
            df["Rating"].min(),

    }


# ==========================================================
# SIMPAN DATASET
# ==========================================================

def save_dataset(df, csv_path):
    """
    Menyimpan dataframe ke CSV.
    """

    if is_supabase_configured():
        _save_supabase_dataset(fill_missing_value(df))
        return

    csv_path = Path(csv_path)

    df.to_csv(
        csv_path,
        index=False,
        encoding="utf-8-sig"
    )


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    # Karena file sudah dipindahkan ke dataset/
    dataset_path = Path(
        "D:\skripsi\web_skincare\dataset\Clean_dataset_preprocessed.csv"
    )

    dataset = load_dataset(
        dataset_path
    )

    print("=" * 60)
    print("DATASET BERHASIL DIBACA")
    print("=" * 60)

    print(
        "Jumlah baris:",
        len(dataset)
    )

    print(
        "Jumlah kolom:",
        len(dataset.columns)
    )

    print()

    print(
        dataset_info(dataset)
    )

    print()

    print("5 produk dengan rating tertinggi:")

    print(
        dataset[
            [
                "Brand",
                "Name",
                "Type",
                "Rating",
                "Type_skin"
            ]
        ].head()
    )
