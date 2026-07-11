# =============================================
# METRICS COMPONENT
# =============================================

import streamlit as st
from datetime import datetime
from config.constants import PREMIUM_COLORS

def render_metrics():
    """Render premium metrics cards"""
    history = st.session_state.get("history", [])
    
    total = len(history)
    topics = len(set([h['topic'] for h in history])) if history else 0
    quizzes = st.session_state.get("quiz_count", 0)
    today_count = len([h for h in history if h.get('date') == datetime.now().strftime("%Y-%m-%d")])
    
    col1, col2, col3, col4 = st.columns(4)
    
    metrics = [
        (col1, "📚", total, "Total Sessions"),
        (col2, "📝", quizzes, "Quizzes Generated"),
        (col3, "📖", topics, "Topics Learned"),
        (col4, "⏰", today_count, "Today's Activity")
    ]
    
    for col, icon, value, label in metrics:
        with col:
            st.markdown(f"""
            <div class="metric-card">
                <div class="metric-icon">{icon}</div>
                <div class="metric-value">{value}</div>
                <div class="metric-label">{label}</div>
            </div>
            """, unsafe_allow_html=True)
