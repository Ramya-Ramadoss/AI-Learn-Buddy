# =============================================
# HEADER COMPONENT
# =============================================

import streamlit as st
from config.constants import BRAND_NAME, APP_SUBTITLE, APP_VERSION

def render_header():
    """Render premium header"""
    st.markdown(f"""
    <div class="main-header">
        <div class="main-title">🎓 {BRAND_NAME} AI Learning Buddy</div>
        <div class="main-subtitle">{APP_SUBTITLE}</div>
        <div style="margin-top: 12px; color: #64748b; font-size: 12px;">✨ {APP_VERSION}</div>
    </div>
    """, unsafe_allow_html=True)
