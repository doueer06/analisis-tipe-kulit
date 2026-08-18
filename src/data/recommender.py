from pathlib import Path
import joblib
import ast

from sklearn.metrics.pairwise import cosine_similarity

from src.data.data_loader import load_dataset

DATA_DIR = Path(__file__).resolve().parents[2] / "dataset"

DATASET_PATH = DATA_DIR / (
    "Clean_dataset_preprocessed.csv"
)

VECTORIZER_PATH = DATA_DIR / (
    "tfidf_vectorizer.pkl"
)

MATRIX_PATH = DATA_DIR / (
    "tfidf_matrix.pkl"
)


# =========================================================
# Q19 QUERY MAPPING
# =========================================================

Q19_QUERY_MAPPING = {

    "Membantu menjaga dan meningkatkan kelembapan kulit":
        "hydration moisturizer moisture humectant emollient hydrated aloe vera glycerin hyaluronic acid panthenol ceramide lembap",

    "Membantu mengontrol minyak berlebih":
        "sebum oily mattifying oil control shine greasy niacinamide salicylic acid zinc pca berminyak",

    "Membantu mencerahkan kulit dan mengurangi tampilan kusam":
        "brightening glow radiant vitamin c niacinamide alpha arbutin pigmentation dull skin mencerahkan kusam",

    "Membantu merawat jerawat, bruntusan, atau komedo":
        "acne breakout pimple blemish blackhead salicylic acid bha tea tree centella jerawat komedo bruntusan",

    "Membantu menenangkan kulit dan mengurangi rasa tidak nyaman":
        "soothing calming redness irritation sensitive centella aloe vera panthenol allantoin kulit sensitif",

    "Membantu menyamarkan noda atau bekas jerawat":
        "pigmentation dark spot acne marks post acne vitamin c niacinamide alpha arbutin bekas jerawat noda",
}
# =========================================================
# GET Q19 QUERY
# =========================================================

def get_q19_query(answer):

    return Q19_QUERY_MAPPING.get(
        answer,
        ""
    )

# =========================================================
# Q20 INGREDIENT MAPPING
# =========================================================

Q20_INGREDIENT_MAPPING = {

    "Alkohol": [
        "alcohol denat",
        "denatured alcohol",
        "sd alcohol",
        "ethanol",
        "ethyl alcohol",
        "isopropyl alcohol",
    ],

    "Pewangi atau parfum (Fragrance)": [
        "fragrance",
        "parfum",
    ],

    "Bahan pengawet (Paraben)": [
        "paraben",
        "methyl parahydroxybenzoate",
    ],
}

class SkinRecommender:

    def __init__(self):

        self.dataset = load_dataset(
            DATASET_PATH
        ).reset_index(drop=True)

        self.vectorizer = joblib.load(
            VECTORIZER_PATH
        )

        stored_matrix = joblib.load(
            MATRIX_PATH
        )

        # Dataset dapat berubah urutan atau bertambah setelah model disimpan.
        # Transform ulang memakai vocabulary yang sama agar indeks produk dan
        # baris matriks selalu sejajar, termasuk saat data berasal dari DB.
        if "clean_document" in self.dataset.columns:
            documents = (
                self.dataset["clean_document"]
                .fillna("")
                .astype(str)
            )
            self.tfidf_matrix = self.vectorizer.transform(documents)
        elif stored_matrix.shape[0] == len(self.dataset):
            self.tfidf_matrix = stored_matrix
        else:
            raise ValueError(
                "Jumlah data dan matriks TF-IDF berbeda, serta kolom "
                "'clean_document' tidak tersedia untuk membangun ulang matriks."
            )


    def search_by_q19(self, answer):

        query = get_q19_query(answer)

        if not query:
            return self.dataset.copy()

        query_vector = self.vectorizer.transform(
            [query]
        )

        similarity = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        result = self.dataset.copy()

        result["similarity"] = similarity

        result = result.sort_values(
            by="similarity",
            ascending=False
        )

        return result

    def filter_by_skin_type(self, skin_type):

        skin_key = skin_type.lower().replace(
            " skin",
            ""
        )

        result = self.dataset.copy()

        def is_matching_skin(value):

            try:
                skin_list = ast.literal_eval(value)

                return skin_key in skin_list

            except (ValueError, SyntaxError, TypeError):

                return False

        mask = result["skin_list"].apply(
            is_matching_skin
        )

        return result[mask].copy()

    # =========================================================
    # FILTER Q20 - INGREDIENTS
    # =========================================================

    def filter_by_ingredients(
        self,
        products,
        avoided_ingredients
    ):

        if not avoided_ingredients:
            return products.copy()

        if (
            "Tidak ada kandungan tertentu yang ingin saya hindari"
            in avoided_ingredients
        ):
            return products.copy()

        result = products.copy()

        for answer in avoided_ingredients:

            keywords = Q20_INGREDIENT_MAPPING.get(
                answer,
                []
            )

            if not keywords:
                continue

            for keyword in keywords:

                result = result[
                    ~result["Ingredients"]
                    .fillna("")
                    .str.contains(
                        keyword,
                        case=False,
                        na=False,
                        regex=False
                    )
                ]

        return result

    def recommend(
        self,
        skin_type,
        q19_answer,
        q20_answers=None,
        top_n=3
    ):

        # =====================================================
        # 1. FILTER SKIN TYPE
        # =====================================================

        result = self.filter_by_skin_type(
            skin_type
        )

        # =====================================================
        # 2. FILTER Q20
        # =====================================================

        result = self.filter_by_ingredients(
            result,
            q20_answers
        )

        # =====================================================
        # 3. TF-IDF Q19
        # =====================================================

        query = get_q19_query(
            q19_answer
        )

        if query:

            query_vector = self.vectorizer.transform(
                [query]
            )

            product_indices = result.index

            filtered_matrix = self.tfidf_matrix[
                product_indices
            ]

            similarity = cosine_similarity(
                query_vector,
                filtered_matrix
            ).flatten()

            result = result.copy()

            result["similarity"] = similarity

        else:

            result = result.copy()

            result["similarity"] = 0.0

        # =========================================================
        # ALASAN REKOMENDASI
        # =========================================================

        def get_recommendation_reason(row):

            reasons = []

            # Cocok dengan tipe kulit
            reasons.append(
                f"Cocok untuk kulit {skin_type}"
            )

            # Cek bahan yang dihindari
            if q20_answers:

                avoided_names = []

                for answer in q20_answers:

                    if answer in Q20_INGREDIENT_MAPPING:

                        avoided_names.append(answer)

                if avoided_names:

                    reasons.append(
                        "Tidak mengandung "
                        + ", ".join(avoided_names)
                    )

            # Kebutuhan dari Q19
            if q19_answer:

                reasons.append(
                    f"Sesuai dengan kebutuhan: {q19_answer}"
                )

            return reasons

        result["recommendation_reasons"] = result.apply(
            get_recommendation_reason,
            axis=1
        )

        # =========================================================
        # CATEGORY MAPPING
        # =========================================================

        CATEGORY_MAPPING = {

            "Facial Wash": [
                "Facial Wash"
            ],

            "Toner": [
                "Toner"
            ],

            "Moisturizer": [
                "Moisturizer"
            ],

            "Sunscreen": [
                "Sunscreen"
            ],
        }
        
        # =====================================================
        # 4. TOP 3 PER KATEGORI
        # =====================================================

        recommendations = {}

        for category, types in CATEGORY_MAPPING.items():

            category_products = result[
                result["Type"].isin(types)
            ].copy()

            category_products = category_products.sort_values(
                by="similarity",
                ascending=False
            )

            recommendations[category] = (
                category_products.head(top_n)
            )

        return recommendations

# =========================================================
# CREATE RECOMMENDER
# =========================================================

def create_recommender():
    return SkinRecommender()
