import streamlit as st
from src.components.product_card import render_product_card


def _render_home_legacy(dataset):
    if st.session_state.get("scroll_home_top", False):

        st.components.v1.html(
            """
            <script>
                const scrollToTop = () => {
                    window.parent.scrollTo(0, 0);

                    const doc = window.parent.document;

                    [
                        'section.main',
                        '[data-testid="stAppViewContainer"]',
                        '[data-testid="stMain"]',
                        '[data-testid="stMainBlockContainer"]'
                    ].forEach(selector => {

                        const element = doc.querySelector(selector);

                        if (element) {
                            element.scrollTop = 0;
                        }

                    });
                };

                setTimeout(scrollToTop, 50);
                setTimeout(scrollToTop, 200);
                setTimeout(scrollToTop, 500);
            </script>
            """,
            height=0
        )

        st.session_state.scroll_home_top = False

    st.markdown("<div style='margin-top: 150px;'></div>", unsafe_allow_html=True)

    st.title(" Skinmatch")
    st.subheader("Kenali Kulitmu, Temukan Perawatannya")

    st.write("""
    Setiap orang memiliki kondisi dan karakteristik kulit yang berbeda. Karena itu, memilih produk skincare yang sesuai dengan kebutuhan kulit menjadi salah satu langkah penting dalam menjaga dan merawat kesehatan kulit wajah.
    Skinmatch hadir sebagai sistem berbasis web yang membantu kamu mengenali tipe kulit wajah dengan cara yang sederhana dan mudah dipahami. Melalui serangkaian pertanyaan mengenai kondisi dan karakteristik kulit, Skinmatch akan menganalisis jawaban yang diberikan untuk menentukan tipe kulit yang sesuai.
    Tidak hanya memberikan hasil analisis, Skinmatch juga membantu kamu memahami karakteristik dari tipe kulit yang dimiliki serta memberikan rekomendasi produk skincare yang dapat disesuaikan dengan kebutuhan perawatan. Rekomendasi tersedia dalam beberapa kategori, mulai dari Facial Wash, Toner, Moisturizer, hingga Sunscreen, sehingga kamu dapat menemukan pilihan produk dengan lebih mudah.
    """)

    st.markdown("---")

    st.markdown("## Cara Menggunakan Skinmatch")

    st.markdown("""
    <style>

    .flow-container{
        display:flex;
        justify-content:space-between;
        align-items:center;
        margin-top:30px;
        margin-bottom:30px;
    }

    .flow-card{
        width:220px;
        background:white;
        border-radius:18px;
        padding:20px;
        text-align:center;
        box-shadow:0 4px 15px rgba(0,0,0,0.08);
        transition:0.3s;
        border:1px solid #E5E7EB;
    }

    .flow-card:hover{
        transform:translateY(-5px);
    }

    .flow-icon{
        font-size:45px;
        margin-bottom:10px;
    }

    .flow-title{
        font-size:20px;
        font-weight:bold;
        color:#47568C;
        margin-bottom:10px;
    }

    .flow-desc{
        font-size:14px;
        color:#666;
        line-height:1.6;
    }

    .arrow{
        font-size:40px;
        color:#47568C;
        font-weight:bold;
    }

    /* ==========================================================
    CARD TIPE KULIT
    ========================================================== */

    .skin-card {
        height: 550px;
        box-sizing: border-box;

        padding: 28px 26px;

        border-radius: 12px;

        display: flex;
        flex-direction: column;

        margin-bottom: 20px;
    }

    .skin-title {
        font-size: 21px;
        font-weight: 700;

        line-height: 1.7;

        margin-bottom: 22px;
    }

    .skin-desc {
        font-size: 17px;

        line-height: 1.95;

        margin: 0;
    }


    /* ==========================================================
    WARNA CARD
    ========================================================== */

    .skin-oily {
        background: #e8f7ed;
        color: #16823b;
    }

    .skin-dry {
        background: #e7f0fc;
        color: #0870d1;
    }

    .skin-combination {
        background: #fffbe5;
        color: #a87900;
    }

    .skin-normal {
        background: #e8f7ed;
        color: #16823b;
    }

    .skin-sensitive {
        background: #fde9e9;
        color: #df3545;
    }

    </style>

    <div class="flow-container">

    <div class="flow-card">

    <div class="flow-icon">👤</div>

    <div class="flow-title">
    Login / Daftar
    </div>

    <div class="flow-desc">
    Masuk atau buat akun untuk menyimpan hasil analisis dan melihat riwayat pemeriksaan kulitmu.
    </div>

    </div>

    <div class="arrow">➜</div>

    <div class="flow-card">

    <div class="flow-icon">📝</div>

    <div class="flow-title">
    Isi Pertanyaan
    </div>

    <div class="flow-desc">
    Jawab pertanyaan mengenai kondisi dan karakteristik kulit wajah sesuai dengan keadaan yang kamu alami.
    </div>

    </div>

    <div class="arrow">➜</div>

    <div class="flow-card">

    <div class="flow-icon">🔍</div>

    <div class="flow-title">
    Analisis
    </div>

    <div class="flow-desc">
    Sistem akan menganalisis jawaban untuk menentukan tipe kulit wajah berdasarkan karakteristik yang kamu berikan.
    </div>

    </div>

    <div class="arrow">➜</div>

    <div class="flow-card">

    <div class="flow-icon">🧴</div>

    <div class="flow-title">
    Rekomendasi
    </div>

    <div class="flow-desc">
    Dapatkan rekomendasi produk skincare yang sesuai dengan tipe dan kebutuhan kulitmu.
    </div>

    </div>

    </div>

    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### Jenis Kulit dan Karakteristiknya")

    st.markdown("""
    <style>
    .skin-card {
        min-height: 245px;
        padding: 20px;
        border-radius: 8px;
        box-sizing: border-box;
        margin-bottom: 10px;
    }

    .skin-title {
        font-weight: 600;
        font-size: 16px;
        margin-bottom: 16px;
    }

    .skin-desc {
        font-size: 14px;
        line-height: 1.7;
        margin-left: 20px;
    }

    .skin-oily {
        background-color: #e8f8ed;
        color: #16843b;
    }

    .skin-dry {
        background-color: #e7f0fc;
        color: #0864c5;
    }

    .skin-combination {
        background-color: #fffce5;
        color: #9a7600;
    }

    .skin-normal {
        background-color: #e8f8ed;
        color: #16843b;
    }

    .skin-sensitive {
        background-color: #fde9e9;
        color: #d93645;
    }
    </style>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4, col5 = st.columns(5)


    with col1:
        st.markdown(
            """
    <div class="skin-card skin-oily">
    <div class="skin-title">🟡 Oily Skin (Kulit Berminyak)</div>
    <div class="skin-desc">
    Kulit berminyak merupakan kondisi kulit yang menghasilkan sebum dalam jumlah lebih banyak. Produksi minyak yang berlebih membuat wajah cenderung tampak mengilap dan terasa lebih berminyak dibandingkan tipe kulit lainnya.

    Ciri-ciri:

    Wajah lebih mudah terlihat mengilap atau berminyak.
    Pori-pori, terutama di area hidung, pipi, dan dagu, cenderung lebih terlihat.
    Lebih mudah mengalami komedo dan jerawat akibat minyak yang dapat menyumbat pori-pori.
    Produksi minyak biasanya lebih terasa pada area T-zone (dahi, hidung, dan dagu).
    </div>
    </div>
    """,
            unsafe_allow_html=True
        )


    with col2:
        st.markdown(
            """
    <div class="skin-card skin-dry">
    <div class="skin-title">🔵 Dry Skin (Kulit Kering)</div>
    <div class="skin-desc">
    Kulit kering terjadi ketika kulit memiliki kadar minyak atau sebum yang relatif rendah sehingga kemampuan kulit dalam mempertahankan kelembapan menjadi lebih terbatas. Kondisi ini dapat membuat kulit terasa kurang nyaman dan tampak kurang bercahaya.

    Ciri-ciri:

    Kulit terasa kencang atau tertarik, terutama setelah mencuci wajah.
    Tekstur kulit dapat terasa kasar dan terlihat bersisik.
    Wajah cenderung tampak kusam.
    Dapat mengalami pengelupasan pada kondisi tertentu.
    Garis-garis halus atau tekstur kulit dapat terlihat lebih jelas.
    </div>
    </div>
    """,
            unsafe_allow_html=True
        )


    with col3:
        st.markdown(
            """
    <div class="skin-card skin-combination">
    <div class="skin-title">🟣 Combination Skin (Kulit Kombinasi)</div>
    <div class="skin-desc">
    Kulit kombinasi merupakan kondisi ketika karakteristik kulit berbeda pada beberapa bagian wajah. Satu area dapat menghasilkan lebih banyak minyak, sementara area lainnya cenderung lebih kering.

    Ciri-ciri:

    Area T-zone seperti dahi, hidung, dan dagu biasanya lebih berminyak.
    Area pipi dapat terasa lebih kering atau memiliki produksi minyak yang lebih rendah.
    Pori-pori pada area tertentu dapat terlihat lebih besar.
    Kondisi kulit dapat berbeda antara satu bagian wajah dengan bagian lainnya.
    Masalah kulit seperti komedo atau jerawat dapat muncul terutama pada area yang lebih berminyak.
    </div>
    </div>
    """,
            unsafe_allow_html=True
        )


    with col4:
        st.markdown(
            """
    <div class="skin-card skin-normal">
    <div class="skin-title">🟢 Normal Skin (Kulit Normal)</div>
    <div class="skin-desc">
    Kulit normal merupakan kondisi kulit yang relatif seimbang dalam hal produksi minyak dan kelembapan. Kulit biasanya tidak terlalu berminyak maupun terlalu kering dan cenderung memiliki kondisi yang stabil.

    Ciri-ciri:

    Kulit terasa nyaman dan tidak terlalu berminyak maupun kering.
    Tekstur kulit cenderung halus.
    Pori-pori relatif kecil atau tidak terlalu terlihat.
    Wajah tampak sehat dan segar.
    Tidak mudah mengalami masalah seperti jerawat atau iritasi.
    Umumnya lebih mudah menyesuaikan diri dengan berbagai jenis produk perawatan.
    </div>
    </div>
    """,
            unsafe_allow_html=True
        )


    with col5:
        st.markdown(
            """
    <div class="skin-card skin-sensitive">
    <div class="skin-title">🔴 Sensitive Skin (Kulit Sensitif)</div>
    <div class="skin-desc">
    Kulit sensitif merupakan kondisi kulit yang lebih mudah memberikan reaksi terhadap faktor tertentu, baik dari produk perawatan maupun lingkungan. Reaksi tersebut dapat muncul ketika kulit terpapar bahan atau kondisi yang tidak sesuai.

    Ciri-ciri:

    Mudah mengalami kemerahan.
    Dapat terasa perih, panas, terbakar, gatal, atau menyengat.
    Lebih mudah mengalami iritasi setelah menggunakan produk tertentu.
    Dapat bereaksi terhadap faktor lingkungan seperti paparan matahari atau kondisi tertentu.
    Membutuhkan perhatian lebih dalam memilih produk skincare.
    </div>
    </div>
    """,
            unsafe_allow_html=True
        )

    st.markdown("---")

    st.markdown("### Produk dengan Rating Tertinggi")

    st.write(
        "Berikut produk skincare dengan rating tertinggi "
        "berdasarkan penilaian pengguna. "
        "Informasi produk bersumber dari Female Daily."
    )

    top_rated = dataset[
        (dataset["Rating"] >= 4.5) &
        (dataset["Total Reviewers"] >= 100)
    ].sort_values(
        by=["Rating", "Total Reviewers"],
        ascending=[False, False]
    ).head(30)

    for _, row in top_rated.iterrows():

        render_product_card(row)


# ==========================================================
# HOME REDESIGN
# ==========================================================

HOME_CSS = """
<style>
:root {
    --sm-ink: #17231d;
    --sm-muted: #65726b;
    --sm-green: #2f7d5a;
    --sm-line: #e6e8e2;
}

.block-container {
    max-width: 1180px;
    padding-top: 2.5rem;
    padding-bottom: 6rem;
}

.skinmatch-hero {
    min-height: 480px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    padding: 76px 30px;
    margin: 12px 0 76px;
    border: 1px solid #ece8df;
    border-radius: 30px;
    background:
        radial-gradient(circle at 12% 20%, rgba(120,171,139,.16), transparent 28%),
        radial-gradient(circle at 88% 78%, rgba(226,189,150,.20), transparent 28%),
        #faf8f3;
}

.home-eyebrow,
.section-kicker {
    color: var(--sm-green);
    font-size: 12px;
    font-weight: 800;
    letter-spacing: .14em;
    text-transform: uppercase;
}

.home-eyebrow {
    margin-bottom: 26px;
}

.skinmatch-hero h1 {
    max-width: 920px;
    margin: 0;
    color: var(--sm-ink);
    font-family: Georgia, 'Times New Roman', serif;
    font-size: clamp(52px, 7vw, 90px) !important;
    font-weight: 400 !important;
    line-height: .98 !important;
    letter-spacing: -.055em;
}

.skinmatch-hero h1 span {
    color: var(--sm-green);
    font-style: italic;
}

.skinmatch-hero p {
    max-width: 690px;
    margin: 30px auto 0;
    color: var(--sm-muted);
    font-size: 18px;
    line-height: 1.75;
}

.home-section {
    margin-bottom: 88px;
}

.section-heading {
    display: grid;
    grid-template-columns: .85fr 1.15fr;
    gap: 48px;
    align-items: end;
    margin-bottom: 32px;
}

.section-kicker {
    margin-bottom: 10px;
}

.section-heading h2,
.product-section-title {
    margin: 0;
    color: var(--sm-ink);
    font-family: Georgia, 'Times New Roman', serif;
    font-size: clamp(35px, 4vw, 52px);
    font-weight: 400;
    line-height: 1.06;
    letter-spacing: -.035em;
}

.section-heading > p,
.product-section-copy {
    margin: 0;
    color: var(--sm-muted);
    font-size: 16px;
    line-height: 1.75;
}

.process-grid {
    display: grid;
    grid-template-columns: repeat(4, minmax(0, 1fr));
    border-top: 1px solid var(--sm-line);
    border-bottom: 1px solid var(--sm-line);
}

.process-item {
    min-height: 228px;
    padding: 30px 24px;
    border-right: 1px solid var(--sm-line);
}

.process-item:last-child {
    border-right: 0;
}

.process-number {
    display: grid;
    place-items: center;
    width: 36px;
    height: 36px;
    margin-bottom: 40px;
    border-radius: 50%;
    color: #fff;
    background: var(--sm-green);
    font-size: 12px;
    font-weight: 800;
}

.process-item h3 {
    margin: 0 0 12px;
    color: var(--sm-ink);
    font-size: 18px;
}

.process-item p {
    margin: 0;
    color: var(--sm-muted);
    font-size: 14px;
    line-height: 1.7;
}

.skin-type-grid {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 18px;
}

.skin-type-card {
    --card-accent: #3f7a61;
    --card-tint: #e5f1e9;
    position: relative;
    min-height: 310px;
    padding: 32px;
    border: 1px solid var(--sm-line);
    border-radius: 22px;
    background: #fff;
    overflow: hidden;
}

.skin-type-card::after {
    content: "";
    position: absolute;
    right: -55px;
    bottom: -75px;
    width: 180px;
    height: 180px;
    border-radius: 50%;
    background: var(--card-tint);
}

.skin-type-card:last-child {
    grid-column: 1 / -1;
    min-height: 270px;
}

.skin-type-topline {
    display: flex;
    align-items: center;
    gap: 12px;
    margin-bottom: 22px;
}

.skin-dot {
    width: 11px;
    height: 11px;
    border-radius: 50%;
    background: var(--card-accent);
    box-shadow: 0 0 0 6px var(--card-tint);
}

.skin-label {
    color: var(--card-accent);
    font-size: 11px;
    font-weight: 800;
    letter-spacing: .13em;
    text-transform: uppercase;
}

.skin-type-card h3 {
    position: relative;
    z-index: 1;
    margin: 0 0 14px;
    color: var(--sm-ink);
    font-family: Georgia, 'Times New Roman', serif;
    font-size: 31px;
    font-weight: 400;
}

.skin-type-card p {
    position: relative;
    z-index: 1;
    max-width: 92%;
    margin: 0 0 18px;
    color: var(--sm-muted);
    font-size: 14px;
    line-height: 1.7;
}

.skin-type-card ul {
    position: relative;
    z-index: 1;
    display: grid;
    gap: 8px;
    margin: 0;
    padding: 0;
    color: #39473f;
    font-size: 13px;
    list-style: none;
}

.skin-type-card li::before {
    content: "\\2713";
    margin-right: 9px;
    color: var(--card-accent);
    font-weight: 800;
}

.skin-dry { --card-accent: #567a9d; --card-tint: #e7eff7; }
.skin-combination { --card-accent: #9b752b; --card-tint: #f7efd8; }
.skin-normal { --card-accent: #557c52; --card-tint: #e7f0e4; }
.skin-sensitive { --card-accent: #a75d65; --card-tint: #f7e7e7; }

.product-section-title {
    margin-bottom: 8px;
    font-size: 42px;
}

.product-section-copy {
    max-width: 660px;
    margin-bottom: 28px;
}

/* Streamlit theme menu: Dark */
.stApp[data-skinmatch-theme="dark"] {
    --sm-ink: #f1f5f2;
    --sm-muted: #aab6ae;
    --sm-green: #72c495;
    --sm-line: #334239;
}

.stApp[data-skinmatch-theme="dark"] .skinmatch-hero {
    border-color: #34433a;
    background:
        radial-gradient(circle at 12% 20%, rgba(86, 164, 119, .15), transparent 29%),
        radial-gradient(circle at 88% 78%, rgba(174, 127, 83, .13), transparent 28%),
        #151d19;
}

.stApp[data-skinmatch-theme="dark"] .process-item h3,
.stApp[data-skinmatch-theme="dark"] .skin-type-card h3,
.stApp[data-skinmatch-theme="dark"] .skin-type-card li {
    color: #e9efeb;
}

.stApp[data-skinmatch-theme="dark"] .skin-type-card {
    border-color: #34433a;
    background: #18211c;
}

.stApp[data-skinmatch-theme="dark"] .skin-type-card::after {
    opacity: .16;
}

.stApp[data-skinmatch-theme="dark"] .skin-type-card p {
    color: #aab6ae;
}

.stApp[data-skinmatch-theme="dark"] .skin-dot {
    box-shadow: 0 0 0 6px rgba(114, 196, 149, .12);
}

@media (max-width: 850px) {
    .section-heading { grid-template-columns: 1fr; gap: 18px; }
    .process-grid { grid-template-columns: repeat(2, 1fr); }
    .process-item:nth-child(2) { border-right: 0; }
    .process-item:nth-child(-n+2) { border-bottom: 1px solid var(--sm-line); }
}

@media (max-width: 640px) {
    .block-container { padding-left: 16px; padding-right: 16px; }
    .skinmatch-hero { min-height: 410px; padding: 58px 20px; }
    .skinmatch-hero h1 { font-size: 47px !important; }
    .skinmatch-hero p { font-size: 16px; }
    .process-grid, .skin-type-grid { grid-template-columns: 1fr; }
    .process-item { border-right: 0; border-bottom: 1px solid var(--sm-line); }
    .process-item:last-child { border-bottom: 0; }
    .skin-type-card:last-child { grid-column: auto; }
}
</style>
"""


def render_home(dataset):
    if st.session_state.get("scroll_home_top", False):
        st.components.v1.html(
            """
            <script>
                const scrollToTop = () => window.parent.scrollTo(0, 0);
                setTimeout(scrollToTop, 50);
                setTimeout(scrollToTop, 250);
            </script>
            """,
            height=0,
        )
        st.session_state.scroll_home_top = False

    st.markdown(HOME_CSS, unsafe_allow_html=True)
    st.markdown(
        """
        <section class="skinmatch-hero">
            <div class="home-eyebrow">Skinmatch Personal Skin Guide</div>
            <h1>Kenali <span>kulitmu</span>,<br>temukan perawatannya.</h1>
            <p>
                Pahami karakter kulit wajahmu melalui analisis sederhana,
                lalu temukan rekomendasi skincare yang lebih sesuai dengan
                kondisi dan kebutuhanmu.
            </p>
        </section>

        <section class="home-section">
            <div class="section-heading">
                <div>
                    <div class="section-kicker">Cara kerja</div>
                    <h2>Empat langkah untuk memahami kulitmu.</h2>
                </div>
                <p>
                    Skinmatch mengubah jawaban tentang kondisi kulit sehari-hari
                    menjadi hasil tipe kulit, karakteristik, dan pilihan produk
                    yang relevan—tanpa proses yang rumit.
                </p>
            </div>
            <div class="process-grid">
                <article class="process-item"><div class="process-number">01</div><h3>Login atau daftar</h3><p>Masuk agar hasil analisis dan riwayat pemeriksaan dapat tersimpan.</p></article>
                <article class="process-item"><div class="process-number">02</div><h3>Isi kuesioner</h3><p>Jawab sesuai kondisi kulit yang benar-benar kamu rasakan sehari-hari.</p></article>
                <article class="process-item"><div class="process-number">03</div><h3>Kenali tipe kulit</h3><p>Sistem menghitung karakteristik dominan dari seluruh jawabanmu.</p></article>
                <article class="process-item"><div class="process-number">04</div><h3>Lihat rekomendasi</h3><p>Temukan produk berdasarkan tipe, kebutuhan, dan bahan yang dihindari.</p></article>
            </div>
        </section>

        <section class="home-section">
            <div class="section-heading">
                <div>
                    <div class="section-kicker">Kenali karakteristiknya</div>
                    <h2>Lima tipe kulit, lima kebutuhan berbeda.</h2>
                </div>
                <p>
                    Kondisi kulit dapat berubah karena cuaca, aktivitas, hormon,
                    dan produk yang digunakan. Gunakan informasi ini sebagai
                    panduan awal untuk mengenali pola kulitmu.
                </p>
            </div>
            <div class="skin-type-grid">
                <article class="skin-type-card">
                    <div class="skin-type-topline"><span class="skin-dot"></span><span class="skin-label">Tipe 01</span></div>
                    <h3>Oily Skin</h3><p>Produksi sebum lebih tinggi sehingga wajah lebih mudah tampak mengilap.</p>
                    <ul><li>Minyak dominan pada area T-zone</li><li>Pori-pori cenderung lebih terlihat</li><li>Lebih mudah mengalami komedo atau jerawat</li></ul>
                </article>
                <article class="skin-type-card skin-dry">
                    <div class="skin-type-topline"><span class="skin-dot"></span><span class="skin-label">Tipe 02</span></div>
                    <h3>Dry Skin</h3><p>Kadar minyak alami lebih rendah sehingga kulit sulit mempertahankan kelembapan.</p>
                    <ul><li>Terasa kencang setelah mencuci wajah</li><li>Tekstur dapat terasa kasar atau bersisik</li><li>Wajah cenderung terlihat kusam</li></ul>
                </article>
                <article class="skin-type-card skin-combination">
                    <div class="skin-type-topline"><span class="skin-dot"></span><span class="skin-label">Tipe 03</span></div>
                    <h3>Combination Skin</h3><p>Karakter kulit berbeda pada beberapa bagian wajah dalam waktu yang sama.</p>
                    <ul><li>T-zone lebih berminyak</li><li>Pipi dapat terasa normal atau kering</li><li>Pori-pori terlihat pada area tertentu</li></ul>
                </article>
                <article class="skin-type-card skin-normal">
                    <div class="skin-type-topline"><span class="skin-dot"></span><span class="skin-label">Tipe 04</span></div>
                    <h3>Normal Skin</h3><p>Produksi minyak dan kelembapan relatif seimbang dengan kondisi yang stabil.</p>
                    <ul><li>Terasa nyaman sepanjang hari</li><li>Tekstur kulit cenderung halus</li><li>Pori-pori relatif kecil atau samar</li></ul>
                </article>
                <article class="skin-type-card skin-sensitive">
                    <div class="skin-type-topline"><span class="skin-dot"></span><span class="skin-label">Tipe 05</span></div>
                    <h3>Sensitive Skin</h3><p>Kulit lebih reaktif terhadap produk, lingkungan, atau perubahan kondisi tertentu.</p>
                    <ul><li>Mudah mengalami kemerahan atau gatal</li><li>Dapat terasa perih, panas, atau menyengat</li><li>Perlu lebih cermat memilih kandungan skincare</li></ul>
                </article>
            </div>
        </section>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="section-kicker">Pilihan komunitas</div>
        <h2 class="product-section-title">Produk dengan rating tertinggi</h2>
        <p class="product-section-copy">
            Pilihan produk berdasarkan rating dan jumlah ulasan pengguna.
            Informasi produk bersumber dari Female Daily.
        </p>
        """,
        unsafe_allow_html=True,
    )

    top_rated = dataset[
        (dataset["Rating"] >= 4.5)
        & (dataset["Total Reviewers"] >= 100)
    ].sort_values(
        by=["Rating", "Total Reviewers"],
        ascending=[False, False],
    ).head(30)

    for _, row in top_rated.iterrows():
        render_product_card(row)
