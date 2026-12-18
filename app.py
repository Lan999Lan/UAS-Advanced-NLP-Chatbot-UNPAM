import streamlit as st
import requests
import time

# ============================================================
# 1. KONFIGURASI APLIKASI
# ============================================================

st.set_page_config(
    page_title="Chatbot Akademik UNPAM",
    page_icon="🎓",
    layout="centered"
)

MODEL = "asisten-uas"
API_URL = "http://localhost:11434/api/generate"


# ============================================================
# 2. DESAIN INTERFACE
# ============================================================

st.markdown("""
<style>
    .stApp {
        background-color: #f4f7fb;
    }

    .main .block-container {
        max-width: 900px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    /* HEADER */
    .header {
        background: linear-gradient(120deg, #142d4e, #24558a);
        padding: 28px;
        border-radius: 16px;
        margin-bottom: 25px;
    }

    .header h1 {
        color: #ffffff !important;
        font-size: 27px;
        font-weight: 700;
        margin-bottom: 8px;
    }

    .header p {
        color: #e0eaf5 !important;
        font-size: 14px;
        margin-bottom: 0;
    }

    /* WELCOME */
    .welcome {
        background-color: #ffffff;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #dce5ef;
        margin-bottom: 18px;
    }

    .welcome h3 {
        color: #17365d !important;
        font-size: 21px;
        margin-top: 0;
    }

    .welcome p {
        color: #34445a !important;
        font-size: 15px;
        line-height: 1.7;
    }

    /* MODEL INFO */
    .model-info {
        background-color: #e9f1fa;
        color: #24466d !important;
        padding: 13px;
        border-radius: 10px;
        font-size: 13px;
        margin-top: 15px;
    }

    /* HEADING */
    h4 {
        color: #17365d !important;
        font-weight: 700 !important;
    }

    /* EXAMPLE BUTTONS */
    .stButton > button {
        background-color: #ffffff !important;
        color: #17365d !important;
        border: 1px solid #b8c9dc !important;
        border-radius: 9px;
        min-height: 48px;
    }

    .stButton > button p {
        color: #17365d !important;
        font-weight: 600 !important;
    }

    .stButton > button:hover {
        background-color: #e9f1fa !important;
        border-color: #24558a !important;
    }

    /* CHAT MESSAGE */
    [data-testid="stChatMessage"] {
        border-radius: 12px;
        padding: 15px;
        border: 1px solid #dce5ef;
        background-color: #ffffff !important;
    }

    /* CHAT TEXT */
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"],
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] li,
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] strong {
        color: #24364b !important;
    }

    /* CHAT CAPTION */
    [data-testid="stChatMessage"] [data-testid="stCaptionContainer"],
    [data-testid="stChatMessage"] [data-testid="stCaptionContainer"] p {
        color: #52657a !important;
    }

    /* CHAT INPUT */
    [data-testid="stChatInput"] {
        background-color: #ffffff !important;
        border: 1px solid #b8c9dc !important;
        border-radius: 12px !important;
    }

    [data-testid="stChatInput"] textarea {
        background-color: #ffffff !important;
        color: #24364b !important;
        -webkit-text-fill-color: #24364b !important;
        caret-color: #24558a !important;
    }

    [data-testid="stChatInput"] textarea::placeholder {
        color: #78899c !important;
        -webkit-text-fill-color: #78899c !important;
        opacity: 1 !important;
    }

    [data-testid="stChatInput"] textarea:focus {
        background-color: #ffffff !important;
    }

    /* FOOTER */
    .footer {
        text-align: center;
        color: #596779 !important;
        font-size: 12px;
        padding-top: 25px;
        padding-bottom: 10px;
        line-height: 1.8;
    }
</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. FUNGSI CHATBOT
# ============================================================

def ask(question):

    start_time = time.time()

    response = requests.post(
        API_URL,
        json={
            "model": MODEL,
            "prompt": question,
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    elapsed = time.time() - start_time

    token_count = result.get("eval_count", 0)
    duration = result.get("eval_duration", 0)

    tps = (
        token_count / (duration / 1e9)
        if duration > 0
        else 0
    )

    return result["response"], elapsed, tps


# ============================================================
# 4. HEADER APLIKASI
# ============================================================

st.markdown("""
<div class="header">
    <h1>🎓 Chatbot Akademik UNPAM</h1>
    <p>Asisten Informasi Layanan Akademik Universitas Pamulang</p>
</div>
""", unsafe_allow_html=True)


# ============================================================
# 5. SAMBUTAN PENGGUNA
# ============================================================

st.markdown("""
<div class="welcome">
    <h3>Selamat Datang! 👋</h3>
    <p>
        Silakan ajukan pertanyaan seputar layanan akademik
        Universitas Pamulang. Chatbot ini dirancang untuk
        membantu memberikan informasi secara cepat dan interaktif.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="model-info">
    🤖 Model: Qwen2.5-1.5B-Instruct + QLoRA
    &nbsp; | &nbsp;
    ⚙️ Ollama
</div>
""", unsafe_allow_html=True)


# ============================================================
# 6. RIWAYAT PERCAKAPAN
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and "time" in message:

            st.caption(
                f"⏱️ Waktu respons: {message['time']:.2f} detik"
                f" | ⚡ Kecepatan: {message['tps']:.2f} token/detik"
            )


# ============================================================
# 7. CONTOH PERTANYAAN
# ============================================================

st.markdown("#### 💡 Contoh Pertanyaan")

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "📚 Cara Melihat KRS",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "Bagaimana cara melihat KRS di UNPAM?"
        )
        st.rerun()

    if st.button(
        "📝 Persyaratan Sidang Skripsi",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "Apa saja persyaratan mengikuti sidang skripsi?"
        )
        st.rerun()

with col2:

    if st.button(
        "📅 Informasi Jadwal Kuliah",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "Bagaimana cara melihat jadwal perkuliahan?"
        )
        st.rerun()

    if st.button(
        "🏫 Layanan Akademik UNPAM",
        use_container_width=True
    ):
        st.session_state.pending_question = (
            "Apa saja layanan akademik yang tersedia di UNPAM?"
        )
        st.rerun()


# ============================================================
# 8. INPUT DAN PROSES CHAT
# ============================================================

question = st.chat_input(
    "Tuliskan pertanyaan akademik Anda..."
)

if "pending_question" in st.session_state:

    question = st.session_state.pop("pending_question")


if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner("Sedang menyiapkan jawaban..."):

            try:

                answer, elapsed, tps = ask(question)

                st.markdown(answer)

                st.caption(
                    f"⏱️ Waktu respons: {elapsed:.2f} detik"
                    f" | ⚡ Kecepatan: {tps:.2f} token/detik"
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "time": elapsed,
                    "tps": tps
                })

            except requests.exceptions.RequestException as error:

                st.error(
                    "Tidak dapat terhubung ke Ollama. "
                    "Pastikan aplikasi Ollama sedang berjalan."
                )

                st.caption(str(error))


# ============================================================
# 9. FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    <strong>Chatbot Akademik UNPAM</strong><br>
    Powered by Qwen2.5-1.5B-Instruct + QLoRA<br>
    Universitas Pamulang
</div>
""", unsafe_allow_html=True)