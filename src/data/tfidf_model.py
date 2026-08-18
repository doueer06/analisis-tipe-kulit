from sklearn.feature_extraction.text import TfidfVectorizer

from src.data.preprocessing import preprocess_text


class TFIDFModel:

    def __init__(self):
        self.vectorizer = None
        self.tfidf_matrix = None
        self.dataset = None

    # ======================================================
    # TRAIN MODEL
    # ======================================================

    def fit(self, dataset):

        self.dataset = dataset.copy()

        # Pastikan kolom hasil preprocessing tersedia
        if "clean_document" not in self.dataset.columns:
            raise ValueError(
                "Kolom 'clean_document' tidak ditemukan. "
                "Pastikan menggunakan "
                "Clean_dataset_preprocessed.csv"
            )

        documents = (
            self.dataset["clean_document"]
            .fillna("")
            .astype(str)
        )

        # ==================================================
        # TF-IDF
        # ==================================================

        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            min_df=1,
            max_df=0.95,
            sublinear_tf=True,
            lowercase=False
        )

        self.tfidf_matrix = (
            self.vectorizer.fit_transform(documents)
        )

        return self

    # ======================================================
    # TRANSFORM QUERY
    # ======================================================

    def transform_query(self, query):

        if self.vectorizer is None:
            raise RuntimeError(
                "Model TF-IDF belum dilatih. "
                "Jalankan fit() terlebih dahulu."
            )

        # Hanya query user yang dipreprocess
        query = preprocess_text(query)

        return self.vectorizer.transform([query])

    # ======================================================
    # GET DATASET
    # ======================================================

    def get_dataset(self):

        return self.dataset

    # ======================================================
    # GET TF-IDF MATRIX
    # ======================================================

    def get_matrix(self):

        return self.tfidf_matrix

    # ======================================================
    # GET FEATURE NAMES
    # ======================================================

    def get_feature_names(self):

        if self.vectorizer is None:
            return []

        return self.vectorizer.get_feature_names_out()

    # ======================================================
    # VOCABULARY SIZE
    # ======================================================

    def get_vocab_size(self):

        if self.vectorizer is None:
            return 0

        return len(
            self.vectorizer.vocabulary_
        )


# ==========================================================
# HELPER FUNCTION
# ==========================================================

def train_tfidf(dataset):

    model = TFIDFModel()

    model.fit(dataset)

    return model


# ==========================================================
# DEBUG
# ==========================================================

if __name__ == "__main__":

    from src.data.data_loader import load_dataset

    dataset = load_dataset(
        "dataset/Clean_dataset_preprocessed.csv"
    )

    model = train_tfidf(dataset)

    print("=" * 60)
    print("TF-IDF BERHASIL")
    print("=" * 60)

    print(
        "Jumlah Produk :",
        len(model.get_dataset())
    )

    print(
        "Jumlah Vocabulary :",
        model.get_vocab_size()
    )

    print(
        "Ukuran Matrix :",
        model.get_matrix().shape
    )

    print("=" * 60)