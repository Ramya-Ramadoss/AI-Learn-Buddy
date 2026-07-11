"""
🎓 Nova AI Learning Buddy - Premium Edition v3.0
A modular, production-ready AI learning platform
"""

import streamlit as st
from config.constants import PAGE_CONFIG

# =============================================
# CRITICAL: SET PAGE CONFIG FIRST (MUST BE FIRST STREAMLIT COMMAND)
# =============================================
st.set_page_config(**PAGE_CONFIG)

# NOW import other modules
from config.settings import settings
from services.groq_service import groq_service
from services.prompt_service import prompt_service
from components.styles import load_premium_css
from components.header import render_header
from components.sidebar import render_sidebar
from components.metrics import render_metrics
from components.response_renderer import render_response
from components.footer import render_footer
from utils.session import initialize_session, add_to_history, add_to_chat_history, render_history
from utils.validators import validate_topic, validate_student_answer, validate_activity
from utils.helpers import show_error, show_success, show_warning, show_info

# Load premium CSS after page config
load_premium_css()

# =============================================
# MAIN APPLICATION
# =============================================

def main():
    """Main application entry point"""
    
    # Validate settings
    try:
        settings.validate()
    except ValueError as e:
        st.error(f"❌ Configuration Error: {e}")
        st.info("📝 Please create a `.env` file with `GROQ_API_KEY`")
        st.stop()
    
    # Check Groq service
    if not groq_service.is_available():
        st.error("❌ Failed to initialize Groq API")
        st.info("💡 Please check your API key at https://console.groq.com and internet connection")
        st.stop()
    
    # Initialize session
    initialize_session()
    
    # Render header
    render_header()
    
    # Render metrics
    render_metrics()
    
    # Render sidebar
    activity, difficulty, learning_style, explanation_length, include_tips = render_sidebar()
    
    # ===== MAIN CONTENT AREA =====
    st.divider()
    
    # Two-column layout
    col1, col2 = st.columns([2.5, 1.5])
    
    with col1:
        st.markdown("### 📝 Enter Your Request")
        
        topic = st.text_input(
            "Topic or Question",
            placeholder="Example: Machine Learning, Binary Search, Photosynthesis...",
            help="What would you like to learn about?",
            key="topic_input"
        )
        
        # Show input for Evaluate Answer activity
        student_answer = ""
        if activity == "Evaluate Answer":
            student_answer = st.text_area(
                "Student's Answer",
                height=150,
                placeholder="Paste or type the answer to evaluate...",
                help="Provide the answer you'd like Nova to evaluate",
                key="answer_input"
            )
    
    with col2:
        st.markdown("### 💡 Quick Tips")
        st.markdown("""
        • **Be Specific:** Detailed topics get better responses
        • **Choose Activity:** Select the best activity for your needs
        • **Customize:** Adjust difficulty and learning style
        • **Include Tips:** Enable tips for study hacks
        • **Use History:** Review past responses anytime
        """)
    
    st.divider()
    
    # ===== GENERATE BUTTON =====
    col1, col2, col3 = st.columns([2, 1, 1])
    
    with col1:
        generate_button = st.button(
            "🚀 Generate AI Response",
            use_container_width=True,
            help="Click to get Nova's response"
        )
    
    with col2:
        st.info(f"🎯 {activity}")
    
    with col3:
        st.info(f"📊 {difficulty}")
    
    # ===== PROCESS GENERATION =====
    if generate_button:
        # Validate inputs
        topic_valid, topic_msg = validate_topic(topic)
        if not topic_valid:
            show_error(topic_msg, "Invalid Topic")
            st.stop()
        
        if activity == "Evaluate Answer":
            answer_valid, answer_msg = validate_student_answer(student_answer)
            if not answer_valid:
                show_error(answer_msg, "Invalid Answer")
                st.stop()
        
        # Generate response
        with st.spinner(f"🧠 Nova is preparing your {activity.lower()}..."):
            try:
                # Build prompt
                prompt = prompt_service.build_prompt(
                    activity=activity,
                    topic=topic,
                    student_answer=student_answer,
                    difficulty=difficulty,
                    learning_style=learning_style,
                    explanation_length=explanation_length,
                    include_tips=include_tips
                )
                
                # Generate response
                response, error = groq_service.generate_response(prompt)
                
                if error:
                    show_error(error, "Generation Failed")
                    
                    # Show troubleshooting
                    with st.expander("🔧 Troubleshooting"):
                        st.markdown("""
                        1. Check your Groq API key in `.env`
                        2. Ensure you have sufficient API quota
                        3. Try again in a few seconds (rate limiting)
                        4. [Get Groq API Key](https://console.groq.com)
                        5. [Groq Documentation](https://console.groq.com/docs)
                        """)
                else:
                    # Save to history
                    add_to_history(topic, activity, response)
                    add_to_chat_history("user", f"{activity}: {topic}")
                    add_to_chat_history("nova", response)
                    
                    # Show success
                    show_success(f"Generated {activity.lower()} on '{topic}'", "Complete")
                    
                    # Render response
                    st.divider()
                    render_response(response, activity, difficulty, topic)
                    
            except Exception as e:
                show_error(str(e), "Unexpected Error")
                st.exception(e)
    
    # ===== CHAT MODE =====
    if st.session_state.get("chat_mode", False) and st.session_state.get("chat_history"):
        st.divider()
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
                preview = msg['content'][:250] + "..." if len(msg['content']) > 250 else msg['content']
                st.markdown(f"""
                <div class="chat-nova">
                    <strong>🤖 Nova:</strong><br>
                    {preview}
                </div>
                """, unsafe_allow_html=True)
    
    # ===== HISTORY SECTION =====
    render_history()
    
    # ===== FOOTER =====
    st.divider()
    render_footer()

# =============================================
# APPLICATION ENTRY POINT
# =============================================

if __name__ == "__main__":
    main()
