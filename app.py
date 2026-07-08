import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from streamlit_option_menu import option_menu
import os

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")

st.set_page_config(
    page_title="Nova AI Learning Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)
st.markdown("""
<style>

.main{
    background:#0f172a;
}

.stApp{
    background:linear-gradient(135deg,#0f172a,#111827,#1e293b);
}

.big-title{
    font-size:50px;
    font-weight:700;
    text-align:center;
    color:white;
}

.subtitle{
    text-align:center;
    color:#cbd5e1;
    font-size:20px;
}

.card{
    background:rgba(255,255,255,.08);
    padding:20px;
    border-radius:18px;
    backdrop-filter:blur(15px);
    border:1px solid rgba(255,255,255,.15);
}

div[data-testid="stSidebar"]{
    background:#111827;
}

.stButton>button{
    width:100%;
    height:55px;
    border-radius:12px;
    background:#2563eb;
    color:white;
    font-size:18px;
    font-weight:bold;
}

.stButton>button:hover{
    background:#1d4ed8;
}

</style>
""", unsafe_allow_html=True)
st.markdown("<div class='big-title'>🎓 Nova AI Learning Buddy</div>", unsafe_allow_html=True)

st.markdown(
"<div class='subtitle'>Learn Anything with AI • Explain • Examples • Quiz • Feedback • Ask Anything</div>",
unsafe_allow_html=True)

st.write("")
with st.sidebar:

    st.title("🤖 Nova")

    st.write("Your Personal AI Tutor")

    activity = option_menu(
        "Choose Activity",
        [
            "Explain Concept",
            "Real-Life Example",
            "Generate Quiz",
            "Evaluate Answer",
            "Ask Anything"
        ],
        icons=[
            "book",
            "globe",
            "patch-question",
            "clipboard-check",
            "chat-dots"
        ],
        default_index=0
    )

    difficulty = st.selectbox(
        "Difficulty",
        [
            "Beginner",
            "Intermediate",
            "Advanced"
        ]
    )

    st.divider()

    st.info(
"""
✨ Features

✔ AI Tutor

✔ Quiz Generator

✔ Personalized Feedback

✔ Beginner Friendly

✔ Powered by Gemini
"""
    )
# -----------------------------
# Main Content
# -----------------------------

col1, col2 = st.columns([2, 1])

with col1:

    topic = st.text_input(
        "📚 Enter a Topic",
        placeholder="Example: Machine Learning, Binary Search, Photosynthesis..."
    )

    if activity == "Evaluate Answer":
        student_answer = st.text_area(
            "✍ Enter Student's Answer",
            height=180,
            placeholder="Paste the student's answer here..."
        )
    else:
        student_answer = ""

with col2:

    st.markdown("### ⚙ Learning Preferences")

    learning_style = st.selectbox(
        "Learning Style",
        [
            "Visual",
            "Practical",
            "Exam-Oriented",
            "Conceptual"
        ]
    )

    explanation_length = st.select_slider(
        "Explanation Length",
        options=[
            "Short",
            "Medium",
            "Detailed"
        ],
        value="Medium"
    )

    include_tips = st.toggle(
        "💡 Include Learning Tips",
        value=True
    )

st.divider()
# -----------------------------
# Prompt Builder
# -----------------------------

def build_prompt():

    if activity == "Explain Concept":

        return f"""
You are Nova, an expert AI tutor.

Explain {topic}.

Difficulty: {difficulty}

Learning Style: {learning_style}

Length: {explanation_length}

Requirements:

• Use beginner-friendly language
• Use bullet points
• Explain step-by-step
• Mention common mistakes
• End with a quick summary

"""

    elif activity == "Real-Life Example":

        return f"""
Teach {topic} using one detailed real-world example.

Difficulty: {difficulty}

Requirements:

• Explain the scenario
• Explain why it relates to the topic
• Make it easy to remember

"""

    elif activity == "Generate Quiz":

        return f"""
Generate exactly FIVE multiple-choice questions on {topic}.

Difficulty:
{difficulty}

Each question should contain:

Question

A

B

C

D

Correct Answer

Short Explanation

"""

    elif activity == "Evaluate Answer":

        return f"""
Evaluate this student's answer.

Topic:
{topic}

Student Answer:

{student_answer}

Give:

⭐ Score out of 10

✅ Correct Points

❌ Mistakes

📘 Correct Explanation

🎯 Suggestions for Improvement

"""

    else:

        return f"""
Answer this question professionally.

Question:

{topic}

Difficulty:
{difficulty}

Learning Style:
{learning_style}

Length:
{explanation_length}

"""
# -----------------------------
# Session History
# -----------------------------

if "history" not in st.session_state:
    st.session_state.history = []

# -----------------------------
# Generate Button
# -----------------------------

generate = st.button("🚀 Generate AI Response")
