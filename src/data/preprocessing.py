import re
import pandas as pd

from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from Sastrawi.StopWordRemover.StopWordRemoverFactory import (
    StopWordRemoverFactory,
)


# ==========================================================
# STEMMER & STOPWORDS
# ==========================================================

stemmer = StemmerFactory().create_stemmer()

stop_factory = StopWordRemoverFactory()

STOPWORDS = set(stop_factory.get_stop_words())

CUSTOM_STOPWORDS = {
    "product",
    "produk",
}

STOPWORDS.update(CUSTOM_STOPWORDS)


# ==========================================================
# NORMALIZATION DICTIONARY
# ==========================================================

NORMALIZATION = {

    # OILY
    "oil control": "berminyak",
    "oil-control": "berminyak",
    "sebum control": "berminyak",
    "control excess oil": "berminyak",
    "matte": "berminyak",

    # DRY / HYDRATION
    "hydrating": "melembapkan",
    "hydrate": "melembapkan",
    "hydration": "melembapkan",
    "moisturizing": "melembapkan",
    "moisturising": "melembapkan",
    "moisturizer": "pelembap",
    "moisturiser": "pelembap",

    # ACNE
    "acne prone": "jerawat",
    "anti acne": "jerawat",
    "anti-acne": "jerawat",
    "breakout": "jerawat",
    "blemish": "jerawat",

    # BRIGHTENING
    "brightening": "mencerahkan",
    "glowing": "mencerahkan",
    "glow": "mencerahkan",
    "dark spot": "flek",
    "hyperpigmentation": "flek",

    # CALMING
    "calming": "menenangkan",
    "soothing": "menenangkan",
    "redness": "kemerahan",

    # BARRIER
    "barrier repair": "skin barrier",
    "skin barrier": "skin barrier",
    "ceramide": "skin barrier",

    # PORE
    "pore care": "pori",
    "pore minimizing": "pori",
    "refining pore": "pori",

    # SENSITIVE
    "fragrance free": "sensitif",
    "non irritating": "sensitif",
    "non-irritating": "sensitif",
}


# ==========================================================
# DAFTAR SKIN TYPE
# ==========================================================

ALL_SKIN = [
    "normal",
    "dry",
    "oily",
    "combination",
    "sensitive",
]


# ==========================================================
# PARSE SKIN TYPE DATASET
# ==========================================================

def parse_skin_type(text):
    """
    Mengubah Type_skin menjadi list.

    Contoh:
        "oily" -> ["oily"]

        "combination, oily, sensitive"
        -> ["combination", "oily", "sensitive"]

        "All skin type"
        -> semua tipe kulit
    """

    if pd.isna(text):
        return []

    text = str(text).lower().strip()

    # All skin type
    if "all skin" in text:
        return ALL_SKIN.copy()

    # Normalisasi separator
    text = text.replace("/", ",")
    text = text.replace(";", ",")

    result = []

    for item in text.split(","):

        item = item.strip()

        if not item:
            continue

        item = item.replace("skin type", "")
        item = item.replace("skin", "")
        item = item.strip()

        if item == "combi":
            item = "combination"

        if item in ALL_SKIN and item not in result:
            result.append(item)

    return result


# ==========================================================
# CASE FOLDING
# ==========================================================

def case_folding(text):
    return str(text).lower()


# ==========================================================
# CLEANING
# ==========================================================

def cleaning(text):

    text = str(text)

    # URL
    text = re.sub(r"http\S+", " ", text)
    text = re.sub(r"www\S+", " ", text)

    # HTML
    text = re.sub(r"<.*?>", " ", text)

    # Karakter selain huruf/angka
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)

    # Angka
    text = re.sub(r"\d+", " ", text)

    # Multiple whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ==========================================================
# NORMALIZATION
# ==========================================================

def normalize(text):

    text = str(text).lower()

    for old, new in NORMALIZATION.items():
        text = text.replace(old, new)

    return text


# ==========================================================
# TOKENIZING
# ==========================================================

def tokenizing(text):
    return text.split()


# ==========================================================
# REMOVE STOPWORDS
# ==========================================================

def remove_stopwords(tokens):

    return [
        token
        for token in tokens
        if token not in STOPWORDS
    ]


# ==========================================================
# STEMMING
# ==========================================================

def stemming(tokens):

    return [
        stemmer.stem(token)
        for token in tokens
    ]


# ==========================================================
# PREPROCESS TEXT
# ==========================================================

def preprocess_text(text):

    text = case_folding(text)

    text = cleaning(text)

    text = normalize(text)

    tokens = tokenizing(text)

    tokens = remove_stopwords(tokens)

    tokens = stemming(tokens)

    return " ".join(tokens)


# ==========================================================
# BUILD DOCUMENT
# ==========================================================

def build_document(row):

    return " ".join([
        str(row.get("Brand", "")),
        str(row.get("Name", "")),
        str(row.get("Type", "")),
        str(row.get("Type_skin", "")),
        str(row.get("Description", "")),
        str(row.get("Ingredients", "")),
    ])


# ==========================================================
# PREPROCESS DATASET
# ==========================================================

def preprocess_dataset(df):

    df = df.copy()

    required_columns = [
        "Brand",
        "Name",
        "Type",
        "Type_skin",
        "Description",
        "Ingredients",
    ]

    for col in required_columns:

        if col not in df.columns:
            df[col] = ""

        df[col] = df[col].fillna("").astype(str)

    # Parse skin type
    df["skin_list"] = df["Type_skin"].apply(
        parse_skin_type
    )

    # Build document
    df["document"] = df.apply(
        build_document,
        axis=1
    )

    # Preprocess document
    df["clean_document"] = df["document"].apply(
        preprocess_text
    )

    return df


# ==========================================================
# NORMALIZE SKIN TYPE
# ==========================================================

def normalize_skin_type(skin_type):
    """
    Menyamakan tipe kulit dari questionnaire
    dengan tipe kulit pada dataset.
    """

    if skin_type is None:
        return ""

    skin_type = str(skin_type).strip().lower()

    skin_type = skin_type.replace("skin type", "")
    skin_type = skin_type.replace("skin", "")
    skin_type = skin_type.strip()

    mapping = {
        "oily": "oily",
        "oily skin": "oily",

        "dry": "dry",
        "dry skin": "dry",

        "normal": "normal",
        "normal skin": "normal",

        "combination": "combination",
        "combination skin": "combination",
        "combi": "combination",
        "combination/combi": "combination",

        "sensitive": "sensitive",
        "sensitive skin": "sensitive",
    }

    return mapping.get(
        skin_type,
        skin_type
    )


# ==========================================================
# FILTER SKIN TYPE
# ==========================================================

def filter_skin_type(dataframe, skin_type):
    """
    Produk akan cocok jika:

    User:
        oily

    Dataset:
        oily
        combination, oily
        oily, sensitive
        All skin type

    Semua akan terdeteksi.
    """

    if dataframe is None:
        return pd.DataFrame()

    if dataframe.empty:
        return dataframe.copy()

    if "Type_skin" not in dataframe.columns:
        return dataframe.iloc[0:0].copy()

    target_skin = normalize_skin_type(
        skin_type
    )

    def is_match(value):

        if pd.isna(value):
            return False

        value = str(value).strip().lower()

        # ------------------------------------------
        # ALL SKIN TYPE
        # ------------------------------------------

        if "all skin" in value:
            return True

        if value in [
            "all",
            "all type",
            "all types",
        ]:
            return True

        # ------------------------------------------
        # NORMALISASI SEPARATOR
        # ------------------------------------------

        value = value.replace("/", ",")
        value = value.replace(";", ",")

        # ------------------------------------------
        # PECAH MULTIPLE SKIN TYPE
        # ------------------------------------------

        skin_types = []

        for item in value.split(","):

            item = item.strip()

            if not item:
                continue

            item = item.replace(
                "skin type",
                ""
            )

            item = item.replace(
                "skin",
                ""
            )

            item = item.strip()

            if item == "combi":
                item = "combination"

            skin_types.append(item)

        # ------------------------------------------
        # CEK
        # ------------------------------------------

        return target_skin in skin_types

    mask = dataframe["Type_skin"].apply(
        is_match
    )

    return dataframe[mask].copy()


# ==========================================================
# FILTER CATEGORY
# ==========================================================

def filter_category(dataframe, category):

    if dataframe is None:
        return pd.DataFrame()

    if dataframe.empty:
        return dataframe.copy()

    if "Type" not in dataframe.columns:
        return dataframe.iloc[0:0].copy()

    if category is None:
        return dataframe.copy()

    target = str(category).strip().lower()

    mask = (
        dataframe["Type"]
        .fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
        == target
    )

    return dataframe[mask].copy()


# ==========================================================
# BUILD QUERY
# ==========================================================

def build_query(
    skin_type,
    concerns=None,
    oil_level=None,
    hydration_level=None,
    sensitive_level=None,
):
    """
    Membuat query berdasarkan hasil questionnaire.

    Contoh:

    skin_type:
        Oily

    sensitive_level:
        High

    concerns:
        ["Jerawat"]

    Query yang dibentuk akan menjadi teks
    yang kemudian diproses oleh TF-IDF.
    """

    query_parts = []

    # ------------------------------------------
    # SKIN TYPE
    # ------------------------------------------

    normalized_skin = normalize_skin_type(
        skin_type
    )

    if normalized_skin:
        query_parts.append(
            normalized_skin
        )

    # ------------------------------------------
    # CONCERNS
    # ------------------------------------------

    if concerns:

        if isinstance(
            concerns,
            str
        ):
            concerns = [concerns]

        query_parts.extend(
            str(item)
            for item in concerns
            if item
        )

    # ------------------------------------------
    # OIL LEVEL
    # ------------------------------------------

    if oil_level:
        query_parts.append(
            str(oil_level)
        )

    # ------------------------------------------
    # HYDRATION LEVEL
    # ------------------------------------------

    if hydration_level:
        query_parts.append(
            str(hydration_level)
        )

    # ------------------------------------------
    # SENSITIVE LEVEL
    # ------------------------------------------

    if sensitive_level:
        query_parts.append(
            str(sensitive_level)
        )

    # ------------------------------------------
    # GABUNG
    # ------------------------------------------

    query = " ".join(
        query_parts
    )

    return query.strip()


# ==========================================================
# TEST MODULE
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("TEST PREPROCESSING")
    print("=" * 60)

    # Test preprocess text
    text = """
    Produk hydrating untuk oily skin,
    membantu control excess oil dan acne prone.
    """

    print("\nOriginal:")
    print(text)

    print("\nProcessed:")
    print(preprocess_text(text))

    # Test query
    query = build_query(
        skin_type="Oily",
        concerns=["Jerawat"],
        sensitive_level="High",
    )

    print("\nQuery:")
    print(query)

    # Test skin parser
    test_skin = [
        "oily",
        "normal, dry",
        "combination, oily, sensitive",
        "All skin type",
    ]

    print("\nSkin Parser:")

    for value in test_skin:

        print(
            value,
            "->",
            parse_skin_type(value)
        )

    print("\nPREPROCESSING OK")