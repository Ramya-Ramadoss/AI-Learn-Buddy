# =============================================
# SIDEBAR COMPONENT
# =============================================

import streamlit as st
import json
from datetime import datetime
from streamlit_option_menu import option_menu
from config.constants import *

def render_sidebar() -> tuple:
    """Render premium sidebar with all controls"""
    
    with st.sidebar:
        # Brand Section
        st.markdown("""
        <div class="sidebar-brand">
            <div class="logo">🤖</div>
            <div class="name">Nova</div>
            <div class="tagline">Premium AI Learning Companion</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Status
        st.markdown("""
        <div class="status-indicator">
            <span class="status-dot"></span>
            <span class="status-text">🟢 Connected & Ready</span>
        </div>
        """, unsafe_allow_html=True)
        
        st.caption(f"⚡ Model: {GROQ_MODEL}")
        st.caption(f"🕐 {datetime.now().strftime('%I:%M %p')}")
        
        st.divider()
        
        # Activity Menu
        activity = option_menu(
            "📚 Choose Activity",
            ACTIVITIES,
            icons=[ACTIVITY_ICONS.get(act, "star") for act in ACTIVITIES],
            default_index=0,
            styles={
                "container": {"padding": "0"},
                "icon": {"color": "#60a5fa", "font-size": "18px"},
                "nav-link": {
                    "font-size": "14px",
                    "text-align": "left",
                    "margin": "5px 0",
                    "padding": "12px 15px",
                    "border-radius": "12px",
                    "transition": "all 0.3s ease"
                },
                "nav-link-selected": {
                    "background": "linear-gradient(135deg, rgba(37,99,235,0.3), rgba(124,58,237,0.3))",
                    "border": "1px solid rgba(124,58,237,0.4)",
                    "font-weight": "700",
                    "color": "#a78bfa"
                }
            }
        )
        
        st.divider()
        
        # Preferences
        st.markdown("### ⚙️ Preferences")
        
        difficulty = st.selectbox(
            "📊 Difficulty Level",
            DIFFICULTY_LEVELS,
            help="Adjust the complexity of explanations"
        )
        
        learning_style = st.selectbox(
            "🎯 Learning Style",
            LEARNING_STYLES,
            help="Choose your preferred learning approach"
        )
        
        explanation_length = st.select_slider(
            "📏 Response Length",
            options=EXPLANATION_LENGTHS,
            value="Medium",
            help="How detailed should the responses be?"
        )
        
        include_tips = st.toggle(
            "💡 Learning Tips",
            value=True,
            help="Include study tips and memory tricks"
        )
        
        st.divider()
        
        # Features
        st.markdown("### ✨ Features")
        st.markdown(f"""
        <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 8px; font-size: 12px;">
            {''.join([f'<span style="color: #86efac;">{feature}</span>' for feature in FEATURES])}
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        # Actions
        st.markdown("### ⚙️ Actions")
        
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Clear All", use_container_width=True, help="Clear history and session"):
                st.session_state.history = []
                st.session_state.last_response = ""
                st.session_state.chat_history = []
                st.session_state.quiz_count = 0
                st.success("✅ Cleared!")
                st.rerun()
        
        with col2:
            if st.button("📤 Export", use_container_width=True, help="Export session history"):
                if st.session_state.get("history"):
                    json_str = json.dumps(st.session_state.history, indent=2)
                    st.download_button(
                        label="💾 Download JSON",
                        data=json_str,
                        file_name=f"nova_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
                        mime="application/json",
                        use_container_width=True
                    )
                else:
                    st.info("No history to export")
        
        st.divider()
        
        # About
        st.markdown("### ℹ️ About")
        st.markdown(f"""
        **Nova AI Learning Buddy**
        
        Version: {APP_VERSION}
        
        Your premium AI-powered learning companion designed to make complex topics simple.
        
        [📖 Documentation](https://example.com)
        [🐛 Report Issues](https://example.com)
        [💡 Suggest Features](https://example.com)
        """)
    
    return activity, difficulty, learning_style, explanation_length, include_tips
