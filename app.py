
import streamlit as st
from llm import generate_content

st.set_page_config(
    page_title="LEXORA AI",
    page_icon="✍️",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# ---------- CUSTOM DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --bg: #100B1B;
    --card: #1E1630;
    --purple: #8B5CF6;
    --lavender: #C4B5FD;
    --text: #F5F3FF;
    --muted: #A99BBF;
}

.stApp {
    background: radial-gradient(ellipse at top, #30204A 0%, #100B1B 55%);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 760px !important;
    padding: 2rem 1.2rem 3rem !important;
}

h1, h2, h3, p, label {
    font-family: 'Inter', sans-serif !important;
}

.hero {
    text-align: center;
    padding: 24px 10px 28px;
}

.hero-title {
    font-size: clamp(34px, 8vw, 48px);
    font-weight: 800;
    letter-spacing: -2px;
    color: #E9D5FF;
    margin-bottom: 8px;
}

.hero-subtitle {
    color: #C4B5FD;
    font-size: 16px;
    font-weight: 600;
}

.hero-description {
    color: #A99BBF;
    font-size: 13px;
    line-height: 1.7;
}

.section-heading {
    color: #E9D5FF;
    font-size: 19px;
    font-weight: 700;
    margin: 18px 0 12px;
}

div[data-testid="stRadio"] > div[role="radiogroup"] {
    display: grid;
    grid-template-columns: repeat(2, minmax(0, 1fr));
    gap: 12px;
}

div[data-testid="stRadio"] label {
    background: #211832;
    border: 1px solid #44315D;
    border-radius: 14px;
    padding: 14px 12px;
    min-height: 55px;
    justify-content: center;
    transition: all 0.2s ease;
}

div[data-testid="stRadio"] label:has(input:checked) {
    background: #392454;
    border: 1px solid #A78BFA;
}

div[data-testid="stRadio"] label p {
    color: #F5F3FF !important;
    font-weight: 600;
    font-size: 13px;
}

div[data-testid="stRadio"] label > div:first-child {
    display: none;
}

.stTextArea textarea {
    background: #211832 !important;
    color: #FFFFFF !important;
    border: 1px solid #57416F !important;
    border-radius: 14px !important;
    min-height: 155px;
}

.stTextArea textarea:focus {
    border: 1px solid #A78BFA !important;
    box-shadow: 0 0 0 1px #A78BFA !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #211832;
    border-color: #57416F;
    color: white;
    border-radius: 10px;
}

.stButton > button {
    width: 100%;
    min-height: 50px;
    border: none;
    border-radius: 12px;
    background: linear-gradient(100deg, #9333EA, #6366F1);
    color: white;
    font-weight: 700;
    font-size: 15px;
    transition: 0.2s;
}

.stButton > button:hover {
    border: 1px solid #DDD6FE;
    color: white;
    box-shadow: 0 5px 22px #8B5CF655;
}

div[data-testid="stDownloadButton"] button {
    background: #302044;
    color: #E9D5FF;
    border: 1px solid #70518F;
    border-radius: 10px;
    width: 100%;
}

.output-card {
    background: #211832;
    border: 1px solid #57416F;
    border-radius: 14px;
    padding: 18px;
}

.footer {
    text-align: center;
    color: #8F80A5;
    font-size: 12px;
    padding-top: 28px;
}

hr {
    border-color: #44315D;
}

@media (max-width: 480px) {
    .block-container {
        padding: 1rem 0.8rem 2rem !important;
    }

    .hero {
        padding: 18px 4px 22px;
    }

    .hero-title {
        font-size: 35px;
    }

    div[data-testid="stRadio"] > div[role="radiogroup"] {
        gap: 8px;
    }

    div[data-testid="stRadio"] label {
        padding: 12px 6px;
    }
}
</style>
""", unsafe_allow_html=True)


# ---------- HEADER ----------
st.markdown("""
<div class="hero">
    <div class="hero-title">✍️ LEXORA AI</div>
    <div class="hero-subtitle">
        Your Intelligent Writing Space
    </div>
    <p class="hero-description">
        Create smarter. Write better. Powered by Google Gemini.
    </p>
</div>
""", unsafe_allow_html=True)

st.divider()


# ---------- TOOL SELECTION ----------
st.markdown(
    '<div class="section-heading">✨ Choose Your AI Tool</div>',
    unsafe_allow_html=True
)

tools = [
    "✍️ Blog Writer",
    "✉️ Email Drafter",
    "💻 Code Explainer",
    "📱 Social Media Writer"
]

selected_tool = st.radio(
    "Select a writing tool",
    tools,
    horizontal=True,
    label_visibility="collapsed"
)

mode = selected_tool.split(" ", 1)[1]


# ---------- INPUT SECTION ----------
st.markdown(
    '<div class="section-heading">📝 Your Content</div>',
    unsafe_allow_html=True
)

placeholders = {
    "Blog Writer": "Enter your blog topic and requirements...",
    "Email Drafter": "Describe the email you want to write...",
    "Code Explainer": "Paste your Python or Java code here...",
    "Social Media Writer": "Describe your social media post..."
}

user_input = st.text_area(
    "Your Input",
    placeholder=placeholders[mode],
    height=170,
    label_visibility="collapsed"
)


# ---------- SETTINGS ----------
with st.expander("⚙️ Advanced Writing Settings"):

    creativity = st.selectbox(
        "Writing Creativity",
        ["Balanced", "Precise", "Creative"],
        index=0
    )

    temperature_values = {
        "Precise": 0.2,
        "Balanced": 0.7,
        "Creative": 1.0
    }

    temperature = temperature_values[creativity]


# ---------- GENERATE ----------
if st.button("✨ Generate Content"):

    if not user_input.strip():
        st.warning("Please enter your content requirements.")

    else:
        try:
            with st.spinner("LEXORA AI is creating your content..."):

                result = generate_content(
                    mode=mode,
                    user_input=user_input,
                    temperature=temperature
                )

            st.success("Your content is ready!")

            st.markdown(
                '<div class="section-heading">📄 Generated Output</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                '<div class="output-card">',
                unsafe_allow_html=True
            )

            st.markdown(result)

            st.markdown("</div>", unsafe_allow_html=True)

            st.write("")

            st.download_button(
                "⬇️ Download Your Content",
                data=result,
                file_name="LEXORA_AI_Output.txt",
                mime="text/plain"
            )

        except Exception as error:
            st.error(f"Generation failed: {error}")


# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
    <hr>
    <b>LEXORA AI</b><br>
    Crafted with ❤️ using Python, Streamlit & Google Gemini
</div>
""", unsafe_allow_html=True)
