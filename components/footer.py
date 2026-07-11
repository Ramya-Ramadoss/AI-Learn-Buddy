# =============================================
# FOOTER COMPONENT
# =============================================

import streamlit as st

def render_footer():
    """Render premium footer"""
    st.markdown("""
    <div class="footer">
        <div class="footer-links">
            <span>🎓 <span class="highlight">Nova v3.0</span></span>
            <span>⚡ Powered by <span class="highlight">Groq API</span></span>
            <span>🚀 Built with <span class="highlight">Streamlit</span></span>
            <span>📚 <span class="highlight">Premium Learning</span></span>
        </div>
        <div class="footer-copy">
            Made with ❤️ for Premium AI Learning • Elevate Your Knowledge
        </div>
    </div>
    """, unsafe_allow_html=True)
