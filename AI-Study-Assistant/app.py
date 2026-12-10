
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

st.set_page_config(page_title="StudyBloom", page_icon="🌸", layout="wide")

# ---------- SESSION STATE ----------
if "page" not in st.session_state:
    st.session_state.page = "Home"

# ---------- CSS ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@600;700&family=Poppins:wght@400;500;600;700;800&display=swap');

/* GLOBAL */
.stApp {
    background: linear-gradient(-45deg, #fff0f5, #ffe1ec, #fce5f7, #f6e8ff, #ffdce8);
    background-size: 400% 400%;
    animation: pinkFlow 18s ease infinite;
    color: #43265f;
    font-family: 'Poppins', sans-serif;
}

@keyframes pinkFlow {
    0% { background-position: 0% 50%; }
    25% { background-position: 50% 100%; }
    50% { background-position: 100% 50%; }
    75% { background-position: 50% 0%; }
    100% { background-position: 0% 50%; }
}

/* FLOATING GLOW */
.stApp::before {
    content: "";
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 0;
    background:
        radial-gradient(circle at 15% 20%, rgba(255, 182, 205, 0.30), transparent 25%),
        radial-gradient(circle at 85% 30%, rgba(220, 180, 255, 0.25), transparent 30%),
        radial-gradient(circle at 60% 80%, rgba(255, 205, 225, 0.35), transparent 25%),
        radial-gradient(circle at 30% 90%, rgba(255, 220, 240, 0.25), transparent 30%);
    background-size: 180% 180%;
    animation: floatingGlow 20s ease-in-out infinite alternate;
}

@keyframes floatingGlow {
    0% { background-position: 0% 0%, 100% 20%, 20% 100%, 80% 80%; }
    100% { background-position: 100% 80%, 0% 100%, 80% 0%, 20% 20%; }
}

.block-container {
    max-width: 1250px;
    padding-top: 1.2rem;
    padding-bottom: 3rem;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* GENERAL TEXT */
h1, h2, h3, h4 {
    color: #43265f !important;
}

p, li, label {
    color: #51346f !important;
}

[data-testid="stWidgetLabel"] p {
    color: #43265f !important;
    font-weight: 700 !important;
}

/* SIDEBAR */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #e4d3ff, #ffd9e9);
}

/* DIVIDERS */
hr {
    border-color: #d8b5ee;
}

/* ---------- NAVIGATION ---------- */
.nav-brand {
    font-family: 'Dancing Script', cursive !important;
    font-size: 55px !important;
    font-weight: 700 !important;
    color: #6c4195 !important;
    text-align: center;
    white-space: nowrap;
    margin: 0;
    padding: 0;
    line-height: 1.2;
    text-shadow: 0 2px 8px rgba(177, 119, 208, 0.15);
}

.nav-brand span {
    font-size: 48px;
    margin-right: 8px;
}

.stButton > button {
    background: linear-gradient(135deg, #865ec4, #a07ad7) !important;
    color: white !important;
    border: 2px solid transparent !important;
    border-radius: 30px !important;
    font-weight: 800 !important;
    min-height: 48px;
    box-shadow: 0 4px 12px rgba(106, 68, 155, 0.12);
    transition: all 0.25s ease;
}

.stButton > button p {
    color: white !important;
    font-weight: 800 !important;
}

.stButton > button:hover {
    background: #603c96 !important;
    color: white !important;
    border: 2px solid #ffb5d0 !important;
    transform: translateY(-2px);
    box-shadow: 0 6px 16px rgba(106, 68, 155, 0.25);
}

/* INPUTS */
.stTextInput input {
    background-color: #fffafd !important;
    color: #382450 !important;
    border: 2px solid #d5b4e9 !important;
    border-radius: 14px !important;
}

.stTextInput input::placeholder {
    color: #8b719e !important;
    opacity: 1 !important;
}

.stSelectbox div[data-baseweb="select"] {
    background-color: #fffafd !important;
    border: 2px solid #d5b4e9 !important;
    border-radius: 12px !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: #382450 !important;
}

[data-baseweb="popover"] {
    background-color: #fffafd !important;
}

[role="listbox"] {
    background-color: #fffafd !important;
}

[role="option"] {
    background-color: #fffafd !important;
    color: #382450 !important;
}

[role="option"]:hover {
    background-color: #e8dcff !important;
}

/* CARDS */
.study-card {
    box-sizing: border-box;
    min-height: 225px;
    padding: 25px;
    border-radius: 25px;
    display: flex;
    flex-direction: column;
    justify-content: flex-start;
    box-shadow: 0 8px 20px rgba(91, 55, 131, 0.10);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.study-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 12px 24px rgba(91, 55, 131, 0.15);
}

.study-card h3 {
    margin-top: 12px;
    color: #43265f !important;
}

.study-card p {
    margin-bottom: 0;
    color: #54376f !important;
}

.card-icon {
    font-size: 40px;
}

/* HERO */
.hero {
    background: linear-gradient(135deg, #ff9caf, #ffb2c5);
    padding: 40px;
    border-radius: 30px;
    margin-top: 20px;
    margin-bottom: 30px;
    box-shadow: 0 10px 24px rgba(214, 102, 140, 0.16);
}

.hero h1 {
    font-size: 48px !important;
    line-height: 1.2 !important;
    color: #43265f !important;
    margin-bottom: 10px;
}

.hero p {
    font-size: 18px;
    color: #51346f !important;
}

/* WORKSPACE */
.workspace {
    background: linear-gradient(135deg, #e7d8ff, #f3e7ff);
    padding: 28px;
    border-radius: 25px;
    margin-top: 20px;
    margin-bottom: 25px;
    box-shadow: 0 6px 18px rgba(91, 55, 131, 0.08);
}

.workspace h1 {
    color: #43265f !important;
}

.workspace p {
    color: #54376f !important;
}

/* ABOUT */
.about-card {
    background: linear-gradient(135deg, #f5e7ff, #ffe4f0);
    padding: 28px;
    border-radius: 25px;
    box-shadow: 0 8px 20px rgba(91, 55, 131, 0.08);
}

/* FOOTER */
.footer {
    text-align: center;
    color: #68458d !important;
    padding: 25px;
    font-weight: 600;
}

/* CONTENT */
[data-testid="stMarkdownContainer"] {
    color: #382450;
}

</style>
""", unsafe_allow_html=True)


# ---------- NAVIGATION ----------
nav1, nav2, nav3, nav4 = st.columns([2.4, 1, 1.3, 1])

with nav1:
    st.markdown(
        '<div class="nav-brand"><span>🌸</span>StudyBloom</div>',
        unsafe_allow_html=True
    )

with nav2:
    if st.button("🏠  Home", use_container_width=True):
        st.session_state.page = "Home"

with nav3:
    if st.button("📚  Study Tools", use_container_width=True):
        st.session_state.page = "Study Tools"

with nav4:
    if st.button("💜  About", use_container_width=True):
        st.session_state.page = "About"

st.markdown("---")


# ---------- HOME ----------
if st.session_state.page == "Home":

    st.markdown("""
    <div class="hero">
        <div style="font-size:48px;">🌷 📚 ✨</div>
        <h1>Learn smarter,<br>not harder.</h1>
        <p style="color:white;font-weight:700;">
        Your personal AI-powered learning companion.
        </p>
        <p>
        Understand concepts, create revision notes and practice
        for exams — all in one place.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## 💜 What would you like to do today?")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="study-card" style="background:#e4d7ff;border:1px solid #c5a8ff;">
            <div class="card-icon">💡</div>
            <h3>Understand</h3>
            <p>Learn difficult concepts through simple, detailed explanations.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="study-card" style="background:#ffdeeb;border:1px solid #f3b7d0;">
            <div class="card-icon">📝</div>
            <h3>Revise</h3>
            <p>Create organized and exam-oriented revision notes.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="study-card" style="background:#d9eaff;border:1px solid #acd1ff;">
            <div class="card-icon">🎯</div>
            <h3>Practice</h3>
            <p>Test your knowledge with AI-generated multiple-choice questions.</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("""
    <div class="workspace">
        <h2>✨ Your Study Workspace</h2>
        <p>Everything you need to learn, revise and practice in one place.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("🌸 Start Studying", use_container_width=False):
        st.session_state.page = "Study Tools"
        st.rerun()


# ---------- STUDY TOOLS ----------
elif st.session_state.page == "Study Tools":

    st.markdown("""
    <div class="workspace">
        <h1>✨ Your Study Workspace</h1>
        <p>Choose a learning mode and enter a topic to begin.</p>
    </div>
    """, unsafe_allow_html=True)

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        st.error("Groq API key not found. Please check your .env file.")
    else:

        client = Groq(api_key=api_key, timeout=30.0, max_retries=0)

        mode = st.selectbox(
            "🌟 Select Learning Mode",
            ["Explain Topic", "Make Revision Notes", "Generate MCQs"]
        )

        level = st.selectbox(
            "🎓 Learning Level",
            ["Beginner", "Intermediate", "Advanced"]
        )

        topic = st.text_input(
            "📖 Enter your topic",
            placeholder="e.g. Deep Belief Networks, SQL Transactions..."
        )

        number = 5

        if mode == "Generate MCQs":
            number = st.slider("Number of MCQs", 3, 15, 5)

        def create_prompt(topic, mode, level, number):

            if mode == "Explain Topic":
                return f"""
Explain '{topic}' to a {level} student.

Include:
1. Definition
2. Easy detailed explanation
3. Step-by-step working
4. Real-world examples
5. Important points

Make the content specifically about this topic.
"""

            elif mode == "Make Revision Notes":
                return f"""
Create exam-oriented revision notes on '{topic}' for a {level} student.

Include:
1. Definition
2. Important concepts
3. Key terms
4. Examples
5. Advantages and disadvantages where applicable
6. Quick revision summary

Use headings, tables and bullet points where useful.
"""

            else:
                return f"""
Generate exactly {number} MCQs on '{topic}' for a {level} student.

Each question must have:
- 4 options (A, B, C, D)
- Correct answer
- Explanation

Make the questions topic-specific and vary difficulty.
"""

        if st.button("🌸 Generate My Study Content", type="primary"):

            if not topic.strip():
                st.warning("Please enter a topic.")

            else:

                with st.spinner("✨ Blooming knowledge..."):

                    try:

                        response = client.chat.completions.create(
                            model="openai/gpt-oss-20b",
                            messages=[
                                {
                                    "role": "system",
                                    "content": "You are StudyBloom, a friendly, accurate AI Study Assistant that generates useful topic-specific educational content."
                                },
                                {
                                    "role": "user",
                                    "content": create_prompt(topic, mode, level, number)
                                }
                            ],
                            max_completion_tokens=2048
                        )

                        result = response.choices[0].message.content

                        st.markdown("---")
                        st.markdown("## 🌟 Your Generated Content")
                        st.markdown(f"**📖 Topic:** {topic}")
                        st.markdown(f"**🎓 Level:** {level}")
                        st.markdown(f"**✨ Mode:** {mode}")
                        st.markdown("---")
                        st.markdown(result)

                    except Exception as e:
                        st.error(f"AI generation failed: {e}")


# ---------- ABOUT ----------
elif st.session_state.page == "About":

    st.markdown("""
    <div class="hero">
        <div style="font-size:50px;">🌸</div>
        <h1>About StudyBloom</h1>
        <p style="font-weight:700;">
        A smarter and simpler way to learn.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="about-card">

    ## 📚 What is StudyBloom?

    StudyBloom is an AI-powered study assistant designed to help students
    understand complex concepts, prepare revision notes and practice
    through interactive questions.

    ---

    ## ✨ Features

    - 💡 AI-powered topic explanations
    - 📝 Exam-oriented revision notes
    - 🎯 AI-generated MCQs
    - 🎓 Adjustable learning levels
    - 🌸 Simple and student-friendly interface

    ---

    ## 🛠️ Technology

    - **Python** – Application logic
    - **Streamlit** – User interface
    - **Groq API** – AI content generation
    - **LLM** – AI-powered response generation

    ---

    ## 🎓 Our Goal

    To make studying easier, more engaging and accessible
    through personalized AI-powered learning.

    </div>
    """, unsafe_allow_html=True)


# ---------- FOOTER ----------
st.markdown("""
<div class="footer">
🌸 StudyBloom | Made with 💜 for curious learners
</div>
""", unsafe_allow_html=True)
