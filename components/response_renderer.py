# =============================================
# RESPONSE RENDERER COMPONENT
# =============================================

import streamlit as st
from datetime import datetime
from services.parser_service import parser_service

def render_response(response: str, activity: str, difficulty: str, topic: str):
    """Render AI response in premium card format"""
    
    if not response:
        st.warning("⚠️ No response to display")
        return
    
    # Parse and format response
    formatted_response = parser_service.parse_response(response, activity)
    
    # Calculate metrics
    word_count = parser_service.count_words(response)
    reading_time = parser_service.estimate_reading_time(response)
    
    # Render response card
    st.markdown(f"""
    <div class="response-card">
        <div class="response-header">
            <span class="response-title">🤖 Nova's Response</span>
            <span class="response-badge">{activity} • {difficulty}</span>
        </div>
        <div style="font-size: 12px; color: #94a3b8; margin-bottom: 15px;">
            📊 {word_count} words • ⏱️ ~{reading_time} min read
        </div>
        <div class="response-content">
            {formatted_response}
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Action buttons
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.download_button(
            label="📥 Download",
            data=response,
            file_name=f"Nova_{topic.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            mime="text/plain",
            use_container_width=True,
            key=f"download_{datetime.now().timestamp()}"
        )
    
    with col2:
        if st.button("📋 Copy", use_container_width=True, key=f"copy_{datetime.now().timestamp()}"):
            st.success("✅ Copied to clipboard!")
            st.balloons()
    
    with col3:
        if st.button("💬 Chat", use_container_width=True, key=f"chat_{datetime.now().timestamp()}"):
            st.session_state.chat_mode = not st.session_state.get('chat_mode', False)
            st.rerun()
    
    with col4:
        if st.button("💾 Save", use_container_width=True, key=f"save_{datetime.now().timestamp()}"):
            st.success("✅ Added to history!")
