import streamlit as st
from datetime import datetime

BULAN = {
    1: "Januari",
    2: "Februari",
    3: "Maret",
    4: "April",
    5: "Mei",
    6: "Juni",
    7: "Juli",
    8: "Agustus",
    9: "September",
    10: "Oktober",
    11: "November",
    12: "Desember",
}


def format_date(timestamp):
    dt = datetime.fromisoformat(timestamp)
    return f"{dt.day} {BULAN[dt.month]} {dt.year}"


def render_history_detail():
    if not st.session_state.get("selected_history"):
        st.warning("Riwayat tidak ditemukan. Kembali ke halaman History Analisis.")
        return

    entry = st.session_state.selected_history
    st.markdown("────────────────────────────")
    st.markdown("### Detail Riwayat Analisis")
    st.markdown("────────────────────────────")

    st.write("**Tanggal**")
    st.write(format_date(entry["timestamp"]))
    st.markdown("────────────────────────────")

    st.write("**Username**")
    st.write(entry["username"])
    st.markdown("────────────────────────────")

    st.write("**Hasil Analisis**")
    st.write(f"🟢 {entry['skin_type']}")
    st.markdown("────────────────────────────")

    st.write("**Jawaban User**")
    for number, (question, answer) in enumerate(entry.get("answers", {}).items(), start=1):
        st.write(f"{number}. {question}")
        st.write(answer)
        st.write("")
    st.markdown("────────────────────────────")

    st.write("**Rekomendasi Produk**")
    if entry.get("recommendations"):
        for rec in entry["recommendations"]:
            st.write(f"• {rec}")
    else:
        st.write("• Tidak ada rekomendasi")
    st.markdown("────────────────────────────")

    if st.button("← Kembali"):
        st.session_state.selected_history = None
        st.switch_page("pages/admin.py")
