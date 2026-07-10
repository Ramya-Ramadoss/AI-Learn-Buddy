import streamlit as st
import google.generativeai as genai
from dotenv import load_dotenv
from streamlit_option_menu import option_menu
import os
from datetime import datetime
import json

# =============================================
# SETUP & CONFIGURATION
# =============================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

# API Key Validation
if not API_KEY:
    st.error("❌ Gemini API Key not found. Please check your .env file.")
    st.stop()

try:
    genai.configure(api_key=API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")
except Exception as e:
    st.error(f"❌ Failed to configure Gemini: {str(e)}")
    st.stop()

st.set_page_config(
    page_title="Nova AI Learning Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =============================================
# CUSTOM CSS
# =============================================
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f172a, #111827, #1e293b);
    color: white;
}

/* Title Styles */
.big-title {
    font-size: 50px;
    font-weight: 700;
    text-align: center;
    color: white;
    background: linear-gradient(135deg, #60a5fa, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 5px;
}

.subtitle {
    text-align: center;
    color: #cbd5e1;
    font-size: 18px;
    margin-bottom: 30px;
}

/* Card Styles */
.card {
    background: rgba(255,255,255,.08);
    padding: 20px;
    border-radius: 18px;
    backdrop-filter: blur(15px);
    border: 1px solid rgba(255,255,255,.15);
}

.response-card {
    background: rgba(255,255,255,.08);
    padding: 25px;
    border-radius: 18px;
    margin-top: 20px;
    border: 1px solid rgba(255,255,255,.15);
    backdrop-filter: blur(12px);
    color: white;
    animation: fadeIn 0.5s ease-in;
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(20px); }
    to { opacity: 1; transform: translateY(0); }
}

/* Sidebar Styles */
div[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid rgba(255,255,255,.1);
}

/* Button Styles */
.stButton>button {
    width: 100%;
    height: 55px;
    border-radius: 12px;
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    color: white;
    font-size: 18px;
    font-weight: bold;
    border: none;
    transition: all 0.3s ease;
}

.stButton>button:hover {
    transform: scale(1.02);
    box-shadow: 0 10px 30px rgba(37, 99, 235, 0.4);
}

/* Input Styles */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background: rgba(255,255,255,.05);
    border: 1px solid rgba(255,255,255,.1);
    color: white;
    border-radius: 10px;
}

div[data-testid="stTextInput"] input:focus,
div[data-testid="stTextArea"] textarea:focus {
    border-color: #2563eb;
    box-shadow: 0 0 20px rgba(37, 99, 235, 0.2);
}

/* Select Box Styles */
div[data-testid="stSelectbox"] select,
div[data-testid="stSelectSlider"] {
    background: rgba(255,255,255,.05);
    color: white;
}

/* Metric Cards */
.metric-card {
    background: rgba(255,255,255,.05);
    padding: 15px;
    border-radius: 12px;
    text-align: center;
    border: 1px solid rgba(255,255,255,.08);
}

.metric-value {
    font-size: 28px;
    font-weight: 700;
    color: #60a5fa;
}

.metric-label {
    font-size: 12px;
    color: #94a3b8;
    margin-top: 5px;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    padding: 20px;
    border-top: 1px solid rgba(255,255,255,.05);
    margin-top: 40px;
}

/* Divider */
hr {
    border-color: rgba(255,255,255,.05);
}

/* Toggle */
div[data-testid="stToggle"] {
    color: white;
}

/* Info Box */
div[data-testid="stInfo"] {
    background: rgba(37, 99, 235, 0.1);
    border: 1px solid rgba(37, 99, 235, 0.2);
    color: #93c5fd;
}

/* Warning */
div[data-testid="stWarning"] {
    background: rgba(251, 191, 36, 0.1);
    border: 1px solid rgba(251, 191, 36, 0.2);
    color: #fcd34d;
}

/* Error */
div[data-testid="stError"] {
    background: rgba(239, 68, 68, 0.1);
    border: 1px solid rgba(239, 68, 68, 0.2);
    color: #fca5a5;
}

/* Expander */
.streamlit-expanderHeader {
    background: rgba(255,255,255,.03);
    border-radius: 10px;
}

.streamlit-expanderContent {
    background: rgba(255,255,255,.02);
    border-radius: 0 0 10px 10px;
    padding: 10px;
}

/* Chat Bubble */
.chat-user {
    background: rgba(37, 99, 235, 0.2);
    padding: 12px 18px;
    border-radius: 15px 15px 15px 5px;
    margin: 5px 0;
    border-left: 3px solid #2563eb;
}

.chat-nova {
    background: rgba(124, 58, 237, 0.15);
    padding: 12px 18px;
    border-radius: 15px 15px 5px 15px;
    margin: 5px 0;
    border-right: 3px solid #7c3aed;
}
</style>
""", unsafe_allow_html=True)

# =============================================
# SESSION STATE INITIALIZATION
# =============================================
if "history" not in st.session_state:
    st.session_state.history = []
if "last_response" not in st.session_state:
    st.session_state.last_response = ""
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
if "total_sessions" not in st.session_state:
    st.session_state.total_sessions = 0
if "quiz_count" not in st.session_state:
    st.session_state.quiz_count = 0
if "dark_mode" not in st.session_state:
    st.session_state.dark_mode = True

# =============================================
# HEADER
# =============================================
st.markdown("<div class='big-title'>🎓 Nova AI Learning Buddy</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='subtitle'>Learn Anything with AI • Explain • Examples • Quiz • Feedback • Ask Anything</div>",
    unsafe_allow_html=True
)

# =============================================
# METRICS
# =============================================
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{len(st.session_state.history)}</div>
        <div class="metric-label">📚 Total Sessions</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{st.session_state.quiz_count}</div>
        <div class="metric-label">📝 Quizzes Generated</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{len(set([h['topic'] for h in st.session_state.history]))}</div>
        <div class="metric-label">📖 Topics Learned</div>
    </div>
    """, unsafe_allow_html=True)
with col4:
    today_count = len([h for h in st.session_state.history if h['timestamp'].startswith(datetime.now().strftime("%H"))])
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{today_count}</div>
        <div class="metric-label">⏰ Today's Activity</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# =============================================
# SIDEBAR
# =============================================
with st.sidebar:
    st.title("🤖 Nova")
    st.write("Your Personal AI Tutor")
    st.divider()
    
    # AI Status
    st.markdown("### 📡 AI Status")
    st.success("🟢 Gemini Connected")
    st.caption(f"Model: gemini-2.5-flash")
    st.caption(f"Time: {datetime.now().strftime('%I:%M %p')}")
    st.divider()
    
    # Activity Selection
    activity = option_menu(
        "Choose Activity",
        [
            "Explain Concept",
            "Real-Life Example",
            "Generate Quiz",
            "Evaluate Answer",
            "Ask Anything",
            "Study Plan",
            "Flashcards",
            "Interview Questions"
        ],
        icons=[
            "book",
            "globe",
            "patch-question",
            "clipboard-check",
            "chat-dots",
            "calendar-check",
            "card-list",
            "chat-question"
        ],
        default_index=0
    )
    
    difficulty = st.selectbox(
        "📊 Difficulty",
        ["Beginner", "Intermediate", "Advanced"]
    )
    
    st.divider()
    
    # Features
    st.info("""
    ✨ **Features**
    
    ✔ AI Tutor
    ✔ Quiz Generator
    ✔ Personalized Feedback
    ✔ Study Plans
    ✔ Flashcards
    ✔ Interview Prep
    ✔ Beginner Friendly
    ✔ Powered by Gemini
    """)
    
    st.divider()
    
    # Actions
    st.markdown("### ⚙️ Actions")
    if st.button("🗑️ Clear History", use_container_width=True):
        st.session_state.history = []
        st.session_state.last_response = ""
        st.session_state.chat_history = []
        st.rerun()
    
    if st.button("📤 Export History", use_container_width=True):
        if st.session_state.history:
            json_str = json.dumps(st.session_state.history, indent=2)
            st.download_button(
                label="Download JSON",
                data=json_str,
                file_name="nova_history.json",
                mime="application/json"
            )

# =============================================
# MAIN CONTENT
# =============================================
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
        ["Visual", "Practical", "Exam-Oriented", "Conceptual"]
    )
    
    explanation_length = st.select_slider(
        "Explanation Length",
        options=["Short", "Medium", "Detailed"],
        value="Medium"
    )
    
    include_tips = st.toggle(
        "💡 Include Learning Tips",
        value=True
    )
    
    # Dark/Light Mode Toggle (Visual only)
    dark_mode = st.toggle("🌙 Dark Mode", value=st.session_state.dark_mode)
    st.session_state.dark_mode = dark_mode

st.divider()

# =============================================
# PROMPT ENGINE
# =============================================
def build_prompt():
    """Build the prompt based on selected activity and preferences"""
    
    tips_section = """
    Include:
    • Learning Tips
    • Revision Techniques
    • Memory Tricks
    • Common Mistakes to Avoid
    """ if include_tips else ""
    
    if activity == "Explain Concept":
        return f"""
        You are Nova, an expert AI tutor with 20+ years of teaching experience.
        
        Explain {topic} in simple, beginner-friendly language.
        
        Difficulty: {difficulty}
        Learning Style: {learning_style}
        Length: {explanation_length}
        
        Requirements:
        • Use clear headings and subheadings
        • Use bullet points for easy reading
        • Explain step-by-step with logical progression
        • Provide real-world applications
        • Include common mistakes students make
        • End with a quick summary
        {tips_section}
        
        Format the response with proper markdown for readability.
        """
    
    elif activity == "Real-Life Example":
        return f"""
        You are Nova, an expert AI tutor.
        
        Teach {topic} using ONE detailed, memorable real-world example.
        
        Difficulty: {difficulty}
        Learning Style: {learning_style}
        
        Requirements:
        • Set up a realistic scenario
        • Explain WHY this example relates to {topic}
        • Break down the connection step-by-step
        • Help the student remember this example
        • Show how it applies in everyday life
        {tips_section}
        """
    
    elif activity == "Generate Quiz":
        st.session_state.quiz_count += 1
        return f"""
        You are Nova, an expert AI tutor and quiz master.
        
        Generate exactly FIVE multiple-choice questions on {topic}.
        
        Difficulty: {difficulty}
        Learning Style: {learning_style}
        
        For each question, provide:
        Question
        A. Option
        B. Option
        C. Option
        D. Option
        Correct Answer: [Letter]
        Explanation: [Brief explanation of why this is correct]
        
        Make questions progressively harder if difficulty is Advanced.
        """
    
    elif activity == "Evaluate Answer":
        if not student_answer:
            return "Please provide a student's answer to evaluate."
        
        return f"""
        You are Nova, an expert AI tutor and evaluator.
        
        Evaluate this student's answer on {topic} carefully.
        
        Student Answer:
        {student_answer}
        
        Provide a detailed evaluation with:
        ⭐ Score: X/10 with justification
        ✅ Correct Points Made: List them
        ❌ Mistakes/Gaps: Point them out gently
        📘 Correct Explanation: What the correct answer should be
        🎯 Suggestions for Improvement: Specific, actionable advice
        
        Be encouraging but honest. Help the student improve.
        """
    
    elif activity == "Study Plan":
        return f"""
        You are Nova, an expert AI tutor and study coach.
        
        Create a detailed study plan for learning {topic}.
        
        Difficulty: {difficulty}
        Learning Style: {learning_style}
        
        Include:
        📅 Week 1-4 Breakdown
        📚 Daily Study Schedule (2-3 hours)
        🎯 Milestones and Goals
        📖 Resources to Use
        ✅ Practice Exercises
        📝 Self-Assessment Checklists
        {tips_section}
        
        Make it practical and easy to follow.
        """
    
    elif activity == "Flashcards":
        return f"""
        You are Nova, an expert AI tutor.
        
        Generate 10 flashcards for learning {topic}.
        
        Difficulty: {difficulty}
        Learning Style: {learning_style}
        
        Format each as:
        Flashcard {number}:
        Front: [Question/Concept]
        Back: [Answer/Explanation]
        
        Cover key concepts, definitions, and important facts.
        """
    
    elif activity == "Interview Questions":
        return f"""
        You are Nova, an expert AI tutor and interview coach.
        
        Generate 10 interview questions on {topic}.
        
        Difficulty: {difficulty}
        Learning Style: {learning_style}
        
        Include:
        • 3 Basic Questions
        • 4 Intermediate Questions
        • 3 Advanced Questions
        
        For each question, provide:
        Question
        Expected Answer
        Key Points to Mention
        Follow-up Questions
        
        Make questions realistic for job interviews.
        """
    
    else:  # Ask Anything
        return f"""
        You are Nova, an expert AI tutor.
        
        Answer this question thoroughly and professionally.
        
        Question: {topic}
        Difficulty: {difficulty}
        Learning Style: {learning_style}
        Length: {explanation_length}
        
        Requirements:
        • Clear, comprehensive answer
        • Structured for easy understanding
        • Include examples where helpful
        • Use bullet points for key points
        • End with a summary
        {tips_section}
        """

# =============================================
# GENERATE BUTTON
# =============================================
generate = st.button("🚀 Generate AI Response", use_container_width=True)

# =============================================
# GEMINI API INTEGRATION
# =============================================
if generate:
    if not topic:
        st.warning("⚠️ Please enter a topic first!")
    elif activity == "Evaluate Answer" and not student_answer:
        st.warning("⚠️ Please enter a student answer to evaluate!")
    else:
        with st.spinner("🧠 Nova is thinking..."):
            try:
                # Build prompt
                prompt = build_prompt()
                
                # Get response from Gemini
                response = model.generate_content(prompt)
                
                # Store response
                st.session_state.last_response = response.text
                st.session_state.total_sessions += 1
                
                # Save to history
                st.session_state.history.append({
                    "topic": topic,
                    "activity": activity,
                    "response": response.text,
                    "timestamp": datetime.now().strftime("%I:%M %p")
                })
                
                # Chat format
                st.session_state.chat_history.append({
                    "role": "user",
                    "content": f"Topic: {topic} | Activity: {activity}"
                })
                st.session_state.chat_history.append({
                    "role": "nova",
                    "content": response.text
                })
                
                # Display response in a nice card
                st.markdown(f"""
                <div class="response-card">
                    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 15px;">
                        <h3>🤖 Nova's Response</h3>
                        <span style="font-size: 12px; color: #94a3b8; background: rgba(255,255,255,.1); padding: 5px 12px; border-radius: 20px;">
                            {activity} • {difficulty}
                        </span>
                    </div>
                    <div style="white-space: pre-wrap; line-height: 1.6;">
                        {response.text}
                    </div>
                </div>
                """, unsafe_allow_html=True)
                
                # Download and Copy buttons
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.download_button(
                        label="📥 Download Notes",
                        data=response.text,
                        file_name=f"Nova_Notes_{topic.replace(' ', '_')}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                with col2:
                    if st.button("📋 Copy Response", use_container_width=True):
                        st.write("✅ Copied to clipboard!")
                        st.balloons()
                with col3:
                    if st.button("💬 Chat Format", use_container_width=True):
                        st.session_state.chat_mode = not st.session_state.get('chat_mode', False)
                
            except Exception as e:
                st.error(f"❌ Something went wrong: {str(e)}")
                st.info("💡 Please check your API key and try again.")

# =============================================
# CHAT HISTORY VIEW
# =============================================
if st.session_state.get('chat_mode', False) and st.session_state.chat_history:
    st.markdown("---")
    st.markdown("### 💬 Conversation View")
    
    for msg in st.session_state.chat_history[-10:]:
        if msg['role'] == 'user':
            st.markdown(f"""
            <div class="chat-user">
                <strong>👤 You:</strong><br>
                {msg['content']}
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="chat-nova">
                <strong>🤖 Nova:</strong><br>
                {msg['content'][:300]}{'...' if len(msg['content']) > 300 else ''}
            </div>
            """, unsafe_allow_html=True)

# =============================================
# SESSION HISTORY
# =============================================
if st.session_state.history:
    st.markdown("---")
    st.markdown("### 📚 Session History")
    
    for i, entry in enumerate(reversed(st.session_state.history[-5:])):
        with st.expander(f"📝 {entry['topic']} - {entry['activity']} ({entry['timestamp']})"):
            st.write("**Response:**")
            st.write(entry['response'][:500] + "..." if len(entry['response']) > 500 else entry['response'])

# =============================================
# FOOTER
# =============================================
st.markdown("""
<div class="footer">
    <div style="display: flex; justify-content: center; gap: 20px; flex-wrap: wrap;">
        <span>🎓 Nova AI Learning Buddy v2.0</span>
        <span>⚡ Powered by Gemini AI</span>
        <span>🚀 Built with Streamlit</span>
        <span>📚 Designed for Interactive Learning</span>
    </div>
    <div style="margin-top: 10px; font-size: 12px; opacity: 0.6;">
        Made with ❤️ for the AI Learning Buddy Assignment
    </div>
</div>
""", unsafe_allow_html=True)