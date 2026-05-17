import streamlit as st
import time
from ai_engine import generate_sop

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI SOP Generator",
    page_icon="🚀",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background: linear-gradient(to right, #0f172a, #111827);
    color: white;
}

/* TITLE */
.main-title {
    text-align: center;
    font-size: 60px;
    font-weight: bold;
    color: #38bdf8;
    margin-top: 20px;
}

/* SUBTITLE */
.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 22px;
    margin-bottom: 40px;
}

/* FEATURE BOX */
.feature-box {
    background: rgba(255,255,255,0.05);
    padding: 25px;
    border-radius: 20px;
    border: 1px solid #334155;
    text-align: center;
    height: 180px;
}

/* INPUT CARD */
.input-card {
    background: rgba(255,255,255,0.05);
    padding: 35px;
    border-radius: 25px;
    border: 1px solid #334155;
}

/* OUTPUT BOX */
.output-box {
    background: #111827;
    padding: 30px;
    border-radius: 20px;
    border: 1px solid #475569;
    margin-top: 20px;
    white-space: pre-wrap;
    color: white;
    line-height: 1.7;
}

/* BUTTON */
.stButton > button {
    width: 100%;
    background: #38bdf8;
    color: black;
    font-size: 20px;
    font-weight: bold;
    border-radius: 15px;
    padding: 14px;
    border: none;
}

.stButton > button:hover {
    background: #0ea5e9;
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">🚀 AI SOP Generator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Generate Business-Ready SOPs Instantly Using AI</div>',
    unsafe_allow_html=True
)

# ---------------- FEATURES ----------------
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-box">
        <h2>⚡ Fast Generation</h2>
        <p>Create SOPs within seconds using advanced AI.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-box">
        <h2>🧠 AI Powered</h2>
        <p>Smart AI-generated workflows and documentation.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-box">
        <h2>📄 Professional Output</h2>
        <p>Structured SOPs ready for companies and teams.</p>
    </div>
    """, unsafe_allow_html=True)

st.write("")
st.write("")

# ---------------- INPUT SECTION ----------------
st.markdown('<div class="input-card">', unsafe_allow_html=True)

col1, col2 = st.columns(2)

with col1:
    company = st.text_input(
        "🏢 Company Name",
        placeholder="Enter company name"
    )

with col2:
    role = st.text_input(
        "👨‍💼 Department / Role",
        placeholder="Example: HR, Operations, IT"
    )

task = st.text_area(
    "📌 Describe Task / Process",
    height=180,
    placeholder="Example: Employee onboarding, inventory management, quality inspection..."
)

col3, col4 = st.columns(2)

with col3:
    tone = st.selectbox(
        "🎯 SOP Style",
        ["Professional", "Technical", "Corporate", "Simple"]
    )

with col4:
    detail = st.selectbox(
        "📚 Detail Level",
        ["Short", "Medium", "Detailed"]
    )

generate = st.button("🚀 Generate SOP")

st.markdown('</div>', unsafe_allow_html=True)

# ---------------- AI GENERATION ----------------
if generate:

    if not company or not role or not task:
        st.warning("⚠️ Please fill all required fields")

    else:

        progress = st.progress(0)

        for i in range(100):
            time.sleep(0.01)
            progress.progress(i + 1)

        with st.spinner("🤖 AI is generating your SOP..."):

            try:

                sop = generate_sop(
                    company,
                    role,
                    task,
                    tone,
                    detail
                )

                st.success("✅ SOP Generated Successfully!")

                st.markdown("## 📄 Generated SOP")

                st.markdown(
                    f'<div class="output-box">{sop}</div>',
                    unsafe_allow_html=True
                )

                st.download_button(
                    label="⬇ Download SOP",
                    data=sop,
                    file_name="generated_sop.txt",
                    mime="text/plain"
                )

            except Exception as e:
                st.error(f"❌ Error: {e}")

# ---------------- FOOTER ----------------
st.write("")
st.write("")
st.write("")

st.caption("Built with ❤️ using Streamlit + Featherless AI")