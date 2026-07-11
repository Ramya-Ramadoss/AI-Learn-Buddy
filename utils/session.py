# =============================================
# SESSION MANAGEMENT
# =============================================

import streamlit as st
from config.constants import SESSION_DEFAULTS

def initialize_session():
    """Initialize all session state variables"""
    for key, default_value in SESSION_DEFAULTS.items():
        if key not in st.session_state:
            st.session_state[key] = default_value

def add_to_history(topic: str, activity: str, response: str):
    """Add entry to history"""
    from datetime import datetime
    
    entry = {
        "topic": topic,
        "activity": activity,
        "response": response,
        "timestamp": datetime.now().strftime("%I:%M %p"),
        "date": datetime.now().strftime("%Y-%m-%d"),
        "id": len(st.session_state.history)
    }
    
    st.session_state.history.append(entry)
    st.session_state.last_response = response
    st.session_state.total_sessions = len(st.session_state.history)
    
    if activity == "Generate Quiz":
        st.session_state.quiz_count += 1

def add_to_chat_history(role: str, content: str):
    """Add message to chat history"""
    st.session_state.chat_history.append({
        "role": role,
        "content": content
    })

def get_history():
    """Get session history"""
    return st.session_state.get("history", [])

def clear_session():
    """Clear session data"""
    for key, default_value in SESSION_DEFAULTS.items():
        st.session_state[key] = default_value

def render_history():
    """Render session history"""
    history = st.session_state.get("history", [])
    
    if not history:
        return
    
    st.markdown("---")
    st.markdown("### 📚 Session History")
    
    for entry in reversed(history[-5:]):
        with st.expander(f"📝 {entry['topic']} - {entry['activity']} ({entry['timestamp']})"):
            st.write(f"**Activity:** {entry['activity']}")
            st.write(f"**Topic:** {entry['topic']}")
            st.write(f"**Time:** {entry['timestamp']}")
            st.divider()
            response_preview = entry['response'][:300] + "..." if len(entry['response']) > 300 else entry['response']
            st.write(response_preview)
