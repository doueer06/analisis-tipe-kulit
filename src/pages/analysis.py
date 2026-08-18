from html import escape

import streamlit as st

from src.data.storage import add_history

from src.logic.skin_scoring import (
    QUESTIONS,
    calculate_skin_score,
    determine_skin_type,
    get_skin_characteristic,
)

from src.components.product_card import render_product_card


# ==========================================================
# UI STYLE
# ==========================================================

def analysis_css():

    st.markdown(
        """
        <style>

        /* ==================================================
           PAGE
           ================================================== */

        .block-container {
            max-width: 1050px;
            padding-top: 55px;
            padding-bottom: 100px;
        }


        /* ==================================================
           BACKGROUND QUIZ
           ================================================== */

        .stApp {
            background: #ffffff;
        }


        /* ==================================================
           TITLE
           ================================================== */

        h1 {
            text-align: center;
            font-size: 38px !important;
            font-weight: 700 !important;
            margin-bottom: 8px !important;
        }


        /* ==================================================
           SUBTITLE
           ================================================== */

        .stMarkdown p {
            line-height: 1.6;
        }


        /* ==================================================
           PROGRESS
           ================================================== */

        div[data-testid="stProgress"] {
            margin-top: 10px;
            margin-bottom: 25px;
        }


        /* ==================================================
           QUESTION CONTAINER
           ================================================== */

        div[data-testid="stForm"] {
            max-width: 850px;
            margin-left: auto;
            margin-right: auto;

            background: #ffffff;

            border: 1px solid #e2e5ea;
            border-radius: 14px;

            padding: 24px 28px;

            box-shadow: 0 2px 8px rgba(0, 0, 0, 0.03);
        }


        /* ==================================================
           QUESTION TEXT
           ================================================== */

        .question-number {
            font-size: 13px;
            font-weight: 700;

            color: #7b8190;

            margin-top: 8px;
            margin-bottom: 5px;
        }


        .question-title {
            font-size: 17px;
            font-weight: 600;

            color: #303440;

            margin-bottom: 12px;

            line-height: 1.55;
        }


        /* ==================================================
           RADIO
           ================================================== */

        div[data-testid="stRadio"] {
            margin-bottom: 20px;
        }


        div[data-testid="stRadio"] div[role="radiogroup"] > label {
            width: 75%;
            box-sizing: border-box;

            border: 1px solid #e0e3e8;
            border-radius: 9px;

            padding: 10px 14px;
            margin-bottom: 8px;

            background: #f8f9fb;

            transition: 0.15s ease;
        }


        div[data-testid="stRadio"] div[role="radiogroup"] > label:hover {
            background: #eef1f5;
            border-color: #cbd0d8;
        }


        /* ==================================================
           CHECKBOX
           ================================================== */

        div[data-testid="stCheckbox"] {
            margin-bottom: 7px;
        }


        div[data-testid="stCheckbox"] > label {
            width: 75%;
            box-sizing: border-box;

            border: 1px solid #e0e3e8;

            border-radius: 9px;

            padding: 9px 13px;

            background: #f7f8fa;

            transition: 0.15s ease;
        }


        div[data-testid="stCheckbox"] > label:hover {
            background: #eef1f5;
            border-color: #cbd0d8;
        }


        /* ==================================================
           BUTTON
           ================================================== */

        div[data-testid="stFormSubmitButton"] button {
            min-height: 45px;

            border-radius: 9px;

            font-size: 14px;

            font-weight: 600;
        }


        /* ==================================================
           MOBILE
           ================================================== */

        @media (max-width: 700px) {

            .block-container {
                padding-left: 18px;
                padding-right: 18px;
            }

            h1 {
                font-size: 30px !important;
            }

            div[data-testid="stForm"] {
                max-width: 100%;
                padding: 20px;
            }

            div[data-testid="stRadio"] div[role="radiogroup"] > label,
            div[data-testid="stCheckbox"] > label {
                width: 100%;
            }

        }

        /* ==================================================
           QUIZ REDESIGN OVERRIDES
           ================================================== */

        .stApp {
            background: #f6f7f5;
        }

        .block-container {
            max-width: 960px;
            padding-top: 28px;
            padding-bottom: 64px;
        }

        .quiz-header {
            max-width: 760px;
            margin: 0 auto 22px;
            text-align: center;
        }

        .quiz-eyebrow {
            margin-bottom: 8px;
            color: #2f7d5a;
            font-size: 13px;
            font-weight: 650;
            letter-spacing: .02em;
        }

        .quiz-header h1 {
            margin: 0 0 8px !important;
            color: #17231d;
            font-family: inherit;
            font-size: clamp(30px, 4vw, 40px) !important;
            font-weight: 700 !important;
            letter-spacing: -.025em;
        }

        .quiz-header p {
            max-width: 560px;
            margin: 0 auto;
            color: #69756e;
            font-size: 14px;
        }

        .quiz-progress-meta {
            display: flex;
            align-items: center;
            justify-content: space-between;
            max-width: 840px;
            margin: 0 auto 8px;
            color: #66736c;
            font-size: 12px;
            font-weight: 600;
        }

        div[data-testid="stProgress"] {
            max-width: 840px;
            margin: 0 auto 18px;
        }

        div[data-testid="stProgress"] > div > div > div {
            background-color: #2f7d5a;
        }

        div[data-testid="stForm"] {
            max-width: 840px;
            min-height: 0;
            margin: 0 auto;
            padding: 32px 34px 26px;
            border: 1px solid #e1e5e1;
            border-radius: 16px;
            background: #ffffff;
            box-shadow: 0 8px 24px rgba(37, 58, 46, .05);
        }

        .question-number {
            display: none;
        }

        .question-title {
            max-width: 780px;
            margin: 0 auto 6px;
            color: #1d2922;
            font-family: inherit;
            font-size: clamp(21px, 3vw, 26px);
            font-weight: 650;
            line-height: 1.35;
            text-align: center;
        }

        .question-helper {
            margin-bottom: 22px;
            color: #849087;
            font-size: 13px;
            font-weight: 400;
            letter-spacing: 0;
            text-align: center;
        }

        div[data-testid="stRadio"] {
            margin-bottom: 18px;
        }

        div[data-testid="stRadio"] > div[role="radiogroup"] {
            display: grid;
            grid-template-columns: repeat(2, minmax(0, 1fr));
            gap: 10px;
        }

        div[data-testid="stRadio"] div[role="radiogroup"] > label,
        div[data-testid="stCheckbox"] > label {
            width: 100%;
            min-height: 56px;
            display: flex;
            align-items: center;
            box-sizing: border-box;
            margin: 0;
            padding: 12px 14px;
            border: 1px solid #e0e5df;
            border-radius: 10px;
            background: #fafbfa;
            transition: border-color .15s ease, background .15s ease;
        }

        div[data-testid="stRadio"] div[role="radiogroup"] > label:hover,
        div[data-testid="stCheckbox"] > label:hover {
            border-color: #9eb7a7;
            background: #eef4f0;
        }

        div[data-testid="stRadio"] div[role="radiogroup"] > label:has(input:checked),
        div[data-testid="stCheckbox"] > label:has(input:checked) {
            border-color: #4f8f69;
            background: #e8f2eb;
            box-shadow: inset 3px 0 0 #3f7f59;
        }

        div[data-testid="stRadio"] div[role="radiogroup"] > label p,
        div[data-testid="stCheckbox"] > label p {
            color: #344039;
            font-size: 13px;
            line-height: 1.45;
        }

        div[data-testid="stCheckbox"] {
            width: 100%;
            margin: 0 0 10px;
        }

        div[data-testid="stCheckbox"] > label {
            width: 100% !important;
        }

        div[data-testid="stFormSubmitButton"] button {
            min-height: 44px;
            margin-top: 0;
            border-radius: 9px;
            font-size: 14px;
            font-weight: 600;
        }

        div[data-testid="stFormSubmitButton"] button[kind="primary"] {
            border-color: #2f7d5a;
            background: #2f7d5a;
        }

        div[data-testid="stMarkdownContainer"]:has(.quiz-navigation) {
            margin-top: 18px;
            padding-top: 18px;
            border-top: 1px solid #e7eae7;
        }

        .result-summary {
            max-width: 840px;
            margin: 0 auto 28px;
            padding: 26px 28px;
            border: 1px solid #dce4de;
            border-radius: 16px;
            background: #ffffff;
            box-shadow: 0 8px 24px rgba(37, 58, 46, .05);
        }

        .result-label {
            margin-bottom: 6px;
            color: #2f7d5a;
            font-size: 13px;
            font-weight: 650;
        }

        .result-summary h1 {
            margin: 0 0 8px !important;
            color: #17231d;
            font-family: inherit;
            font-size: 32px !important;
            font-weight: 700 !important;
            text-align: left;
        }

        .result-summary p {
            margin: 0;
            color: #66736c;
            font-size: 14px;
            line-height: 1.6;
        }

        /* Streamlit theme menu: Dark */
        .stApp[data-skinmatch-theme="dark"] {
            background: #111714;
        }

        .stApp[data-skinmatch-theme="dark"] .quiz-header h1,
        .stApp[data-skinmatch-theme="dark"] .question-title {
            color: #eff4f0;
        }

        .stApp[data-skinmatch-theme="dark"] .quiz-header p,
        .stApp[data-skinmatch-theme="dark"] .quiz-progress-meta {
            color: #a8b4ac;
        }

        .stApp[data-skinmatch-theme="dark"] div[data-testid="stForm"] {
            border-color: #34423a;
            background: #19211d;
            box-shadow: 0 8px 24px rgba(0, 0, 0, .18);
        }

        .stApp[data-skinmatch-theme="dark"] .question-helper {
            color: #87968d;
        }

        .stApp[data-skinmatch-theme="dark"] div[data-testid="stRadio"] div[role="radiogroup"] > label,
        .stApp[data-skinmatch-theme="dark"] div[data-testid="stCheckbox"] > label {
            border-color: #39483f;
            background: #202a24;
        }

        .stApp[data-skinmatch-theme="dark"] div[data-testid="stRadio"] div[role="radiogroup"] > label:hover,
        .stApp[data-skinmatch-theme="dark"] div[data-testid="stCheckbox"] > label:hover {
            border-color: #5e806b;
            background: #26362d;
        }

        .stApp[data-skinmatch-theme="dark"] div[data-testid="stRadio"] div[role="radiogroup"] > label:has(input:checked),
        .stApp[data-skinmatch-theme="dark"] div[data-testid="stCheckbox"] > label:has(input:checked) {
            border-color: #69a67f;
            background: #294534;
            box-shadow: inset 3px 0 0 #75c596;
        }

        .stApp[data-skinmatch-theme="dark"] div[data-testid="stRadio"] div[role="radiogroup"] > label p,
        .stApp[data-skinmatch-theme="dark"] div[data-testid="stCheckbox"] > label p {
            color: #e0e8e2;
        }

        .stApp[data-skinmatch-theme="dark"] div[data-testid="stFormSubmitButton"] button[kind="primary"] {
            border-color: #57a875;
            background: #397d55;
        }

        .stApp[data-skinmatch-theme="dark"] div[data-testid="stMarkdownContainer"]:has(.quiz-navigation) {
            border-top-color: #34423a;
        }

        .stApp[data-skinmatch-theme="dark"] .result-summary {
            border-color: #34423a;
            background: #19211d;
            box-shadow: 0 8px 24px rgba(0, 0, 0, .18);
        }

        .stApp[data-skinmatch-theme="dark"] .result-summary h1 {
            color: #eff4f0;
        }

        .stApp[data-skinmatch-theme="dark"] .result-summary p {
            color: #a8b4ac;
        }

        @media (max-width: 700px) {
            .block-container {
                padding-top: 20px;
                padding-left: 15px;
                padding-right: 15px;
            }

            div[data-testid="stForm"] {
                min-height: 0;
                padding: 24px 16px 18px;
            }

            div[data-testid="stRadio"] > div[role="radiogroup"] {
                grid-template-columns: 1fr;
            }

            div[data-testid="stRadio"] div[role="radiogroup"] > label,
            div[data-testid="stCheckbox"] > label {
                min-height: 52px;
            }
        }

        </style>
        """,
        unsafe_allow_html=True
    )


# ==========================================================
# RENDER ANALYSIS
# ==========================================================

def render_analysis(dataset):

    analysis_css()

    if "analysis_view" not in st.session_state:
        st.session_state.analysis_view = "questionnaire"

    # ======================================================
    # LOGIN
    # ======================================================

    if not st.session_state.user:

        st.warning(
            "Silakan login terlebih dahulu untuk melakukan analisis."
        )

        return

    # ======================================================
    # SCROLL KE ATAS SETELAH PINDAH HALAMAN
    # ======================================================

    if st.session_state.get(
        "analysis_scroll_top",
        False
    ):

        st.components.v1.html(
            """
            <script>
            const scrollToTop = () => {

                const doc = window.parent.document;

                // Scroll seluruh kemungkinan container Streamlit
                const selectors = [
                    'section.main',
                    '[data-testid="stAppViewContainer"]',
                    '[data-testid="stMain"]',
                    '[data-testid="stMainBlockContainer"]',
                    'div.main',
                    'body',
                    'html'
                ];

                selectors.forEach(selector => {

                    const element = doc.querySelector(selector);

                    if (element) {
                        element.scrollTop = 0;
                    }

                });

                // Scroll window utama
                window.parent.scrollTo({
                    top: 0,
                    left: 0,
                    behavior: "instant"
                });

            };

            // Jalankan setelah halaman benar-benar dirender
            setTimeout(scrollToTop, 50);
            setTimeout(scrollToTop, 200);
            setTimeout(scrollToTop, 500);
            setTimeout(scrollToTop, 1000);
            </script>
            """,
            height=0
        )

        st.session_state.analysis_scroll_top = False


    # ======================================================
    # HASIL ANALISIS
    # ======================================================

    if st.session_state.analysis_view == "result":

        result = st.session_state.analysis_result
        characteristic = (
            result.get("characteristic")
            or get_skin_characteristic(result["skin_type"])
        )

        st.markdown(
            f"""
            <div class="result-summary">
                <div class="result-label">Hasil Analisis</div>
                <h1>{escape(str(result['skin_type']))}</h1>
                <p>{escape(str(characteristic))}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.header("Rekomendasi Skincare")

        categories = [
            "Facial Wash",
            "Toner",
            "Moisturizer",
            "Sunscreen"
        ]

        for category in categories:

            st.subheader(category)

            products = [
                product
                for product in result["recommendations"]
                if product.get("Type") == category
            ]

            if not products:

                st.warning(
                    f"Tidak ada rekomendasi {category}"
                )

                continue

            for product in products:

                render_product_card(
                    product,
                    show_ingredients=True
                )

        st.markdown(
            "<div style='height: 32px;'></div>",
            unsafe_allow_html=True
        )

        col1, col2 = st.columns(2)

        with col1:
            if st.button(
                "Analisis Ulang",
                use_container_width=True
            ):
                st.session_state.analysis_view = "questionnaire"
                st.session_state.analysis_page = 0
                st.rerun()

        with col2:
            if st.button(
                "Kembali ke Home",
                use_container_width=True
            ):
                st.session_state.page = "Home"
                st.session_state.scroll_home_top = True
                st.rerun()

        return

    # ======================================================
    # SESSION STATE
    # ======================================================

    if (
        "analysis_page" not in st.session_state
        or not isinstance(
            st.session_state.analysis_page,
            int
        )
    ):

        st.session_state.analysis_page = 0


    # ======================================================
    # SIMPAN JAWABAN ANALISIS
    # ======================================================

    if "analysis_answers" not in st.session_state:

        st.session_state.analysis_answers = [
            None
            for _ in QUESTIONS
        ]


    # ======================================================
    # PAGINATION
    # ======================================================

    QUESTIONS_PER_PAGE = 1

    total_questions = len(QUESTIONS)

    total_pages = (
        total_questions
        + QUESTIONS_PER_PAGE
        - 1
    ) // QUESTIONS_PER_PAGE

    current_page = st.session_state.analysis_page

    start_index = (
        current_page
        * QUESTIONS_PER_PAGE
    )

    end_index = min(
        start_index + QUESTIONS_PER_PAGE,
        total_questions
    )


    # ======================================================
    # PROGRESS TEXT
    # ======================================================

    st.markdown(
        f"""
        <div class="quiz-header">
            <div class="quiz-eyebrow">Analisis Tipe Kulit</div>
            <h1>Kenali kondisi kulitmu</h1>
            <p>
                Jawab sesuai kondisi yang paling sering kamu rasakan.
                Tidak ada jawaban benar atau salah.
            </p>
        </div>
        <div class="quiz-progress-meta">
            <span>Pertanyaan {start_index + 1} dari {total_questions}</span>
            <span>{round(((current_page + 1) / total_pages) * 100)}% selesai</span>
        </div>
        """,
        unsafe_allow_html=True
    )


    # ======================================================
    # PROGRESS BAR
    # ======================================================

    progress = (
        (current_page + 1)
        / total_pages
    )

    st.progress(progress)


    # ======================================================
    # FORM
    # ======================================================

    with st.form(
        f"analysis_form_page_{current_page}"
    ):

        # Menyimpan jawaban halaman aktif
        page_answers = {}


        # ==================================================
        # QUESTIONS
        # ==================================================

        for i in range(
            start_index,
            end_index
        ):

            question = QUESTIONS[i]
            question_title = question["question"].split(". ", 1)[-1]
            answer_instruction = (
                "Pilih satu atau lebih jawaban"
                if question.get("multiple", False)
                else "Pilih satu jawaban"
            )


            # ==============================================
            # QUESTION
            # ==============================================

            st.markdown(
                f"""
                <div class="question-title">
                    {question_title}
                </div>
                <div class="question-helper">{answer_instruction}</div>
                """,
                unsafe_allow_html=True
            )


            # ==============================================
            # MULTIPLE CHOICE
            # ==============================================

            if question.get(
                "multiple",
                False
            ):

                previous_answer = (
                    st.session_state.analysis_answers[i]
                )

                if not isinstance(
                    previous_answer,
                    list
                ):

                    previous_answer = []


                answer = []
                checkbox_columns = st.columns(2)

                for j, option in enumerate(
                    question["options"]
                ):

                    with checkbox_columns[j % 2]:
                        checked = st.checkbox(
                            option,
                            value=(
                                option
                                in previous_answer
                            ),
                            key=(
                                f"question_"
                                f"{question['id']}_"
                                f"{j}"
                            )
                        )

                    if checked:

                        answer.append(
                            option
                        )


                page_answers[i] = answer


            # ==============================================
            # SINGLE CHOICE
            # ==============================================

            else:

                previous_answer = (
                    st.session_state.analysis_answers[i]
                )


                if (
                    previous_answer
                    in question["options"]
                ):

                    default_index = (
                        question["options"]
                        .index(previous_answer)
                    )

                else:

                    default_index = None


                answer = st.radio(
                    question["question"],
                    question["options"],
                    index=default_index,
                    key=(
                        f"question_"
                        f"{question['id']}"
                    ),
                    label_visibility="collapsed"
                )


                page_answers[i] = answer


            st.markdown(
                "<div style='height: 10px'></div>",
                unsafe_allow_html=True
            )


        # ==================================================
        # NAVIGATION
        # ==================================================

        st.markdown(
            '<div class="quiz-navigation"></div>',
            unsafe_allow_html=True,
        )

        col1, col2 = st.columns(
            [1, 1]
        )


        # ==================================================
        # PREVIOUS
        # ==================================================

        with col1:

            previous = st.form_submit_button(
                "Sebelumnya",
                use_container_width=True,
                disabled=(
                    current_page == 0
                )
            )


        # ==================================================
        # NEXT
        # ==================================================

        with col2:

            if current_page < total_pages - 1:

                next_button = st.form_submit_button(
                    "Lanjut",
                    use_container_width=True,
                    type="primary"
                )

            else:

                next_button = st.form_submit_button(
                    "Hasil Analisis",
                    use_container_width=True,
                    type="primary"
                )


    # ======================================================
    # SIMPAN JAWABAN HALAMAN AKTIF
    # ======================================================

    for index, answer in page_answers.items():

        st.session_state.analysis_answers[index] = answer


    # ======================================================
    # PREVIOUS PAGE
    # ======================================================

    if previous:

        st.session_state.analysis_page -= 1

        # TAMBAHAN: tandai agar halaman berikutnya scroll ke atas
        st.session_state.analysis_scroll_top = True

        st.rerun()


    # ======================================================
    # NEXT PAGE / SUBMIT
    # ======================================================

    if next_button:

        # ==================================================
        # VALIDASI HALAMAN AKTIF
        # ==================================================

        unanswered = False


        for i in range(
            start_index,
            end_index
        ):

            question = QUESTIONS[i]

            answer = (
                st.session_state.analysis_answers[i]
            )


            # ==============================================
            # MULTIPLE CHOICE
            # ==============================================

            if question.get(
                "multiple",
                False
            ):

                if not answer:

                    unanswered = True

                    break


            # ==============================================
            # SINGLE CHOICE
            # ==============================================

            else:

                if answer is None:

                    unanswered = True

                    break


        if unanswered:

            st.warning(
                "Harap jawab seluruh pertanyaan pada halaman ini terlebih dahulu."
            )

            return


        # ==================================================
        # MASIH ADA PAGE
        # ==================================================

        if current_page < total_pages - 1:

            st.session_state.analysis_page += 1

            # TAMBAHAN: tandai agar halaman berikutnya scroll ke atas
            st.session_state.analysis_scroll_top = True

            st.rerun()


        # ==================================================
        # HALAMAN TERAKHIR
        # ==================================================

        else:

            # ==================================================
            # KUMPULKAN SEMUA JAWABAN
            # ==================================================

            selected_answers = (
                st.session_state.analysis_answers.copy()
            )


            # ==================================================
            # VALIDASI SEMUA JAWABAN
            # ==================================================

            unanswered = False


            for i, answer in enumerate(
                selected_answers
            ):

                # Q7 dan Q20 menggunakan checkbox.

                if QUESTIONS[i].get("multiple", False):

                    if not answer:

                        unanswered = True

                        break


                # RADIO

                else:

                    if answer is None:

                        unanswered = True

                        break


            if unanswered:

                st.warning(
                    "Harap jawab seluruh pertanyaan."
                )

                return


            # ==================================================
            # HITUNG SKOR
            # ==================================================

            skin_score = calculate_skin_score(
                selected_answers
            )


            skin_type = determine_skin_type(
                skin_score
            )


            q19_answer = selected_answers[18]

            q20_answers = selected_answers[19]


            characteristic = get_skin_characteristic(
                skin_type
            )


            # ==================================================
            # RECOMMENDER
            # ==================================================

            recommender = (
                st.session_state.recommender
            )


            result = recommender.recommend(
                skin_type=skin_type,
                q19_answer=q19_answer,
                q20_answers=q20_answers,
                top_n=3
            )


            categories = [
                "Facial Wash",
                "Toner",
                "Moisturizer",
                "Sunscreen",
            ]

            saved_products = []

            for category in categories:
                df = result[category]
                if df.empty:
                    continue
                for _, row in df.iterrows():
                    row = row.copy()
                    saved_products.append(
                        row.to_dict()
                    )

            st.session_state.analysis_result = {
                "skin_type": skin_type,
                "characteristic": characteristic,
                "recommendations": saved_products,
            }

            st.session_state.analysis_view = "result"

            st.session_state.analysis_scroll_top = True

            # ==================================================
            # SIMPAN HISTORY
            # ==================================================

            add_history(

                username=(
                    st.session_state
                    .user["username"]
                ),

                skin_type=skin_type,

                characteristic=characteristic,

                answers={
                    q["question"]: a
                    for q, a in zip(
                        QUESTIONS,
                        selected_answers
                    )
                },

                recommendations=saved_products

            )

            st.rerun()
