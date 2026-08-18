import re


# =========================================================
# QUESTIONS
# =========================================================

QUESTIONS = [
    {
        "id": "Q1",
        "question": "1. Apa yang paling sering Anda rasakan pada kulit wajah Anda?",
        "options": [
            "Kulit terasa kering atau tertarik",
            "Kulit terasa berminyak atau mengkilap",
            "Kulit terasa berminyak di beberapa bagian, tetapi terasa kering di bagian lainnya",
            "Kulit terasa nyaman dan seimbang",
            "Kulit terasa berminyak tetapi tetap nyaman",
        ],
    },

    {
        "id": "Q2",
        "question": "2. Setelah seharian beraktivitas, perubahan apa yang paling terasa pada wajah Anda?",
        "options": [
            "Kulit terasa semakin kering, tertarik, dan/atau lebih mudah terasa perih atau gatal",
            "Kulit terasa lebih kering atau kurang nyaman",
            "Kulit terasa tetap nyaman dan tidak banyak berubah",
            "Kulit mulai terasa berminyak atau mengkilap pada beberapa bagian wajah",
            "Kulit terasa sangat berminyak, lengket, atau seperti terasa lebih kotor",
        ],
    },

    {
        "id": "Q3",
        "question": "3. Setelah mencuci wajah tanpa menggunakan pelembap, apa yang paling Anda rasakan pada kulit wajah?",
        "options": [
            "Kulit terasa sangat kencang hingga tidak nyaman",
            "Kulit terasa kencang dan agak kering",
            "Kulit terasa nyaman dan tidak terlalu kering maupun berminyak",
            "Kulit mulai terasa berminyak setelah beberapa saat",
            "Kulit tetap terasa berminyak",
        ],
    },

    {
        "id": "Q4",
        "question": "4. Bagaimana tekstur kulit wajah Anda?",
        "options": [
            "Sangat kasar dan terasa kering",
            "Cukup kasar atau kurang lembut",
            "Halus dan terasa seimbang",
            "Halus tetapi terasa atau terlihat berminyak",
            "Halus dan terasa nyaman tanpa terasa kering atau berminyak",
        ],
    },

    {
        "id": "Q5",
        "question": "5. Seberapa sering kulit wajah Anda mengalami pengelupasan?",
        "options": [
            "Sangat sering",
            "Sering",
            "Kadang-kadang",
            "Jarang",
            "Tidak pernah",
        ],
    },

    {
        "id": "Q6",
        "question": "6. Bagaimana kondisi kulit wajah Anda saat berada di ruangan ber-AC atau cuaca dingin?",
        "options": [
            "Menjadi sangat kering, tertarik, dan tidak nyaman",
            "Menjadi lebih kering dari biasanya",
            "Tidak mengalami perubahan berarti",
            "Menjadi sedikit lebih berminyak pada beberapa bagian",
            "Mengalami kemerahan, gatal, perih, atau iritasi",
        ],
    },

    {
        "id": "Q7",
        "question": "7. Pada bagian wajah mana pori-pori paling banyak terlihat atau tampak lebih besar?",
        "multiple": True,
        "options": [
            "Hidung",
            "Pipi",
            "Dahi",
            "Dagu",
            "Pori-pori hampir tidak terlihat",
        ],
    },

    {
        "id": "Q8",
        "question": "8. Apakah kondisi kulit wajah Anda terasa berbeda antara satu bagian dengan bagian lainnya?",
        "options": [
            "Tidak, seluruh wajah terasa kering atau tertarik",
            "Tidak, seluruh wajah terasa berminyak",
            "Tidak, seluruh wajah terasa nyaman dan seimbang",
            "Ya, ada bagian yang berminyak dan bagian lain yang kering atau tertarik",
            "Ya, ada bagian yang berminyak dan bagian lain yang tetap nyaman",
        ],
    },

    {
        "id": "Q9",
        "question": "9. Bagaimana kondisi kulit wajah Anda terkait minyak, komedo, atau jerawat?",
        "options": [
            "Wajah sering sangat berminyak dan sering mengalami komedo atau jerawat",
            "Wajah berminyak dan kadang mengalami komedo atau jerawat",
            "Wajah berminyak tetapi jarang mengalami komedo atau jerawat",
            "Wajah tidak terlalu berminyak tetapi kadang mengalami komedo atau jerawat",
            "Wajah tidak berminyak dan tidak mengalami komedo atau jerawat",
        ],
    },

    {
        "id": "Q10",
        "question": "10. Ketika wajah Anda terasa berminyak, bagaimana kondisi kulit Anda?",
        "options": [
            "Berminyak tetapi tetap terasa nyaman",
            "Berminyak dan terasa kurang nyaman",
            "Berminyak dan terasa semakin lengket",
            "Berminyak dan disertai munculnya komedo atau jerawat",
            "Tidak mengalami kulit yang terasa berminyak",
        ],
    },

    {
        "id": "Q11",
        "question": "11. Setelah beraktivitas seharian, apakah terdapat perbedaan kondisi antara bagian dahi, hidung, atau dagu dengan bagian pipi?",
        "options": [
            "Tidak ada perbedaan yang berarti; seluruh wajah terasa relatif sama",
            "Dahi, hidung, dan dagu menjadi berminyak, sedangkan pipi terasa kering atau tertarik",
            "Dahi, hidung, dan dagu menjadi berminyak, sedangkan pipi tetap terasa nyaman",
            "Hampir seluruh wajah menjadi berminyak",
            "Hampir seluruh wajah menjadi kering",
        ],
    },

    {
        "id": "Q12",
        "question": "12. Seberapa sering kulit wajah Anda terasa nyaman tanpa terasa terlalu kering atau terlalu berminyak?",
        "options": [
            "Selalu",
            "Sering",
            "Kadang-kadang",
            "Jarang",
            "Tidak pernah",
        ],
    },

    {
        "id": "Q13",
        "question": "13. Setelah beraktivitas seharian, seberapa sering kulit wajah Anda terasa tidak nyaman, seperti panas, gatal, atau mengalami kemerahan?",
        "options": [
            "Selalu",
            "Sering",
            "Kadang-kadang",
            "Jarang",
            "Tidak pernah",
        ],
    },

    {
        "id": "Q14",
        "question": "14. Setelah beraktivitas seharian, seberapa mudah kulit wajah Anda mengalami iritasi atau menjadi sensitif?",
        "options": [
            "Sangat mudah mengalami iritasi",
            "Mudah mengalami iritasi",
            "Kadang-kadang mengalami iritasi",
            "Jarang mengalami iritasi",
            "Tidak mengalami perubahan atau iritasi",
        ],
    },

    {
        "id": "Q15",
        "question": "15. Seberapa sering kulit wajah Anda terasa perih atau menyengat setelah menggunakan produk skincare tertentu?",
        "options": [
            "Selalu",
            "Sering",
            "Kadang-kadang",
            "Jarang",
            "Tidak pernah",
        ],
    },

    {
        "id": "Q16",
        "question": "16. Seberapa sering kulit wajah Anda terasa panas atau seperti terbakar setelah menggunakan produk skincare tertentu?",
        "options": [
            "Selalu",
            "Sering",
            "Kadang-kadang",
            "Jarang",
            "Tidak pernah",
        ],
    },

    {
        "id": "Q17",
        "question": "17. Seberapa sering kulit wajah Anda terasa gatal setelah menggunakan produk skincare tertentu?",
        "options": [
            "Selalu",
            "Sering",
            "Kadang-kadang",
            "Jarang",
            "Tidak pernah",
        ],
    },

    {
        "id": "Q18",
        "question": "18. Seberapa sering kulit wajah Anda menjadi kemerahan setelah menggunakan produk skincare tertentu?",
        "options": [
            "Selalu",
            "Sering",
            "Kadang-kadang",
            "Jarang",
            "Tidak pernah",
        ],
    },

        {
        "id": "Q19",
        "question": "19. Saat memilih produk skincare, manfaat apa yang paling ingin Anda dapatkan untuk kulit wajah Anda?",
        "options": [
            "Membantu menjaga dan meningkatkan kelembapan kulit",
            "Membantu mengontrol minyak berlebih",
            "Membantu mencerahkan kulit dan mengurangi tampilan kusam",
            "Membantu merawat jerawat, bruntusan, atau komedo",
            "Membantu menenangkan kulit dan mengurangi rasa tidak nyaman",
            "Membantu menyamarkan noda atau bekas jerawat",
        ],
    },

    {
        "id": "Q20",
        "question": "20. Kandungan atau bahan apa yang ingin Anda hindari saat memilih produk skincare?",
        "multiple": True,
        "options": [
            "Alkohol",
            "Pewangi atau parfum (Fragrance)",
            "Bahan pengawet (Paraben)",
            "Tidak ada kandungan tertentu yang ingin saya hindari",
        ],
    },
]


# =========================================================
# SCORE
# =========================================================

SKIN_TYPES = [
    "Dry Skin",
    "Oily Skin",
    "Combination Skin",
    "Normal Skin",
    "Sensitive Skin",
]


# =========================================================
# Q1 - Q12
# =========================================================

SKIN_SCORING = {

    "Q1": {
        "Kering atau tertarik":
            {"Dry Skin": 2},

        "Berminyak atau mengkilap":
            {"Oily Skin": 2},

        "Berminyak di beberapa bagian, kering di bagian lainnya":
            {"Combination Skin": 2},

        "Nyaman dan seimbang":
            {"Normal Skin": 2},

        "Berminyak tetapi tetap nyaman":
            {"Oily Skin": 1, "Combination Skin": 1},
    },


    "Q2": {
        "Semakin kering, tertarik, dan/atau lebih mudah terasa perih/gatal":
            {"Dry Skin": 2, "Sensitive Skin": 1},

        "Lebih kering atau kurang nyaman":
            {"Dry Skin": 2},

        "Tetap nyaman dan tidak banyak berubah":
            {"Normal Skin": 2},

        "Berminyak/mengkilap di beberapa bagian":
            {"Oily Skin": 1, "Combination Skin": 2},

        "Sangat berminyak, lengket/kotor":
            {"Oily Skin": 2},
    },


    "Q3": {
        "Sangat kencang hingga tidak nyaman":
            {"Dry Skin": 2},

        "Kencang dan agak kering":
            {"Dry Skin": 2},

        "Nyaman dan seimbang":
            {"Normal Skin": 2},

        "Mulai berminyak setelah beberapa saat":
            {"Oily Skin": 2, "Combination Skin": 1},

        "Tetap berminyak":
            {"Oily Skin": 2},
    },


    "Q4": {
        "Sangat kasar dan terasa kering":
            {"Dry Skin": 2},

        "Cukup kasar atau kurang lembut":
            {"Dry Skin": 1},

        "Halus dan terasa seimbang":
            {"Normal Skin": 2},

        "Halus tetapi terasa/terlihat berminyak":
            {"Oily Skin": 2, "Combination Skin": 1},

        "Halus dan nyaman tanpa kering/berminyak":
            {"Normal Skin": 2},
    },


    "Q5": {
        "Sangat sering":
            {"Dry Skin": 2},

        "Sering":
            {"Dry Skin": 2},

        "Kadang-kadang":
            {"Dry Skin": 1},

        "Jarang":
            {},

        "Tidak pernah":
            {},
    },


    "Q6": {
        "Sangat kering, tertarik, tidak nyaman":
            {"Dry Skin": 2},

        "Lebih kering dari biasanya":
            {"Dry Skin": 2},

        "Tidak mengalami perubahan berarti":
            {"Normal Skin": 2},

        "Sedikit lebih berminyak di beberapa bagian":
            {"Oily Skin": 1, "Combination Skin": 2},

        "Kemerahan/gatal/perih/iritasi":
            {"Sensitive Skin": 2},
    },


    # Q7 ditangani secara khusus karena multiple choice


    "Q8": {
        "Hampir seluruh wajah terasa kering/tertarik":
            {"Dry Skin": 2},

        "Terutama bagian pipi terasa kering/tertarik":
            {"Dry Skin": 1, "Combination Skin": 2},

        "Beberapa bagian kering, sementara bagian lainnya berminyak":
            {"Oily Skin": 1, "Combination Skin": 2},

        "Seluruh wajah terasa relatif nyaman":
            {"Normal Skin": 2},

        "Hampir seluruh wajah terasa berminyak":
            {"Oily Skin": 2},
    },


    "Q9": {
        "Sangat berminyak + sering komedo/jerawat":
            {"Oily Skin": 2},

        "Berminyak + kadang komedo/jerawat":
            {"Oily Skin": 2},

        "Berminyak tetapi jarang komedo/jerawat":
            {"Oily Skin": 2},

        "Tidak terlalu berminyak + kadang komedo/jerawat":
            {"Combination Skin": 1},

        "Tidak berminyak + tidak komedo/jerawat":
            {},
    },


    "Q10": {
        "Berminyak tetapi tetap terasa nyaman":
            {"Oily Skin": 1},

        "Berminyak dan terasa kurang nyaman":
            {"Oily Skin": 1},

        "Berminyak dan semakin lengket":
            {"Oily Skin": 2},

        "Berminyak dan disertai komedo/jerawat":
            {"Oily Skin": 2},

        "Tidak mengalami kulit yang terasa berminyak":
            {"Normal Skin": 1},
    },


    "Q11": {
        "Tidak ada perbedaan; seluruh wajah relatif sama":
            {"Normal Skin": 2},

        "T-zone berminyak, pipi kering/tertarik":
            {"Oily Skin": 1, "Combination Skin": 2},

        "T-zone berminyak, pipi tetap nyaman":
            {"Oily Skin": 1, "Combination Skin": 2},

        "Hampir seluruh wajah berminyak":
            {"Oily Skin": 2},

        "Hampir seluruh wajah kering":
            {"Dry Skin": 2},
    },


    "Q12": {
        "Selalu":
            {"Normal Skin": 2},

        "Sering":
            {"Normal Skin": 1},

        "Kadang-kadang":
            {"Normal Skin": 1},

        "Jarang":
            {},

        "Tidak pernah":
            {},
    },
}


# =========================================================
# Q13 - Q18
# =========================================================

SENSITIVE_SCORING = {

    "Selalu": 2,
    "Sering": 2,
    "Kadang-kadang": 1,
    "Jarang": 1,
    "Tidak pernah": 0,
}


# =========================================================
# CALCULATE SCORE
# =========================================================

def calculate_skin_score(answers):

    scores = {
        skin_type: 0
        for skin_type in SKIN_TYPES
    }

    # -----------------------------
    # Q1 - Q12
    # -----------------------------

    for index in range(12):

        question = QUESTIONS[index]
        question_id = question["id"]
        answer = answers[index]

        if answer is None:
            continue

        # Q7 adalah multiple choice,
        # jadi dilewati dari scoring biasa
        if question_id == "Q7":
            continue

        scoring = SKIN_SCORING.get(question_id, {})

        if answer in scoring:

            for skin_type, score in scoring[answer].items():
                scores[skin_type] += score
 # ----------------------------- 
    # Q7 - MULTIPLE CHOICE 
    # ----------------------------- 

    q7_answers = answers[6] 

    if q7_answers: 

        if isinstance(q7_answers, list): 

            # Pori-pori hampir tidak terlihat
            # tidak memberikan skor
            selected_areas = [
                area
                for area in q7_answers
                if area != "Pori-pori hampir tidak terlihat"
            ]

            if selected_areas:

                # Area T-zone
                t_zone = {
                    "Hidung",
                    "Dahi",
                    "Dagu"
                }

                # Mengecek apakah user memilih area T-zone
                has_t_zone = any(
                    area in t_zone
                    for area in selected_areas
                )

                # Mengecek apakah user memilih pipi
                has_cheek = "Pipi" in selected_areas

                # T-zone + pipi
                # → Combination lebih dominan
                if has_t_zone and has_cheek:

                    scores["Oily Skin"] += 1
                    scores["Combination Skin"] += 2

                # Hanya area T-zone
                # → Oily
                elif has_t_zone:

                    scores["Oily Skin"] += 2

                # Hanya pipi
                elif has_cheek:

                    scores["Combination Skin"] += 1
    # -----------------------------
    # Q13 - Q18
    # -----------------------------

    for index in range(12, 18):

        answer = answers[index]

        if answer is None:
            continue

        scores["Sensitive Skin"] += SENSITIVE_SCORING.get(
            answer,
            0
        )


    return scores


# =========================================================
# DETERMINE SKIN TYPE
# =========================================================

def determine_skin_type(scores):

    return max(
        scores,
        key=scores.get
    )


# =========================================================
# CHARACTERISTIC
# =========================================================

def get_skin_characteristic(skin_type):

    aliases = {
        "dry": "Dry Skin",
        "dry skin": "Dry Skin",
        "kulit kering": "Dry Skin",
        "tipe kulit kering": "Dry Skin",
        "oily": "Oily Skin",
        "oily skin": "Oily Skin",
        "kulit berminyak": "Oily Skin",
        "tipe kulit berminyak": "Oily Skin",
        "combination": "Combination Skin",
        "combination skin": "Combination Skin",
        "kulit kombinasi": "Combination Skin",
        "tipe kulit kombinasi": "Combination Skin",
        "normal": "Normal Skin",
        "normal skin": "Normal Skin",
        "kulit normal": "Normal Skin",
        "tipe kulit normal": "Normal Skin",
        "sensitive": "Sensitive Skin",
        "sensitive skin": "Sensitive Skin",
        "kulit sensitif": "Sensitive Skin",
        "tipe kulit sensitif": "Sensitive Skin",
    }

    characteristic_map = {

        "Dry Skin":
            "Kulit kering merupakan kondisi kulit dengan kadar minyak atau sebum yang relatif rendah sehingga kulit cenderung terasa kencang dan kurang lembap. Kondisi ini dapat membuat kulit terasa kasar, terlihat kusam, atau mengalami pengelupasan.",
        "Oily Skin":
            "Kulit berminyak merupakan kondisi kulit yang menghasilkan sebum dalam jumlah lebih banyak. Kondisi ini membuat wajah cenderung terlihat mengilap atau terasa berminyak, serta lebih mudah mengalami komedo dan jerawat.",
        "Combination Skin":
            "Kulit kombinasi merupakan kondisi kulit yang memiliki karakteristik berbeda pada beberapa area wajah. Area T-zone seperti dahi, hidung, dan dagu cenderung lebih berminyak, sedangkan area pipi relatif lebih kering atau tidak terlalu berminyak.",
        "Normal Skin":
            "Kulit normal merupakan kondisi kulit yang relatif seimbang dalam hal produksi minyak dan kelembapan. Kulit cenderung tidak terlalu berminyak maupun terlalu kering, serta memiliki tekstur yang relatif halus dan sehat.",
        "Sensitive Skin":
            "Kulit sensitif merupakan kondisi kulit yang lebih mudah memberikan reaksi terhadap faktor tertentu, baik dari produk perawatan maupun lingkungan. Kulit cenderung lebih mudah mengalami rasa perih, panas, gatal, kemerahan, atau iritasi.",
    }

    normalized_skin_type = str(skin_type or "").strip().lower()
    canonical_skin_type = aliases.get(normalized_skin_type, skin_type)

    return characteristic_map.get(
        canonical_skin_type,
        ""
    )
