# =============================================
# PREMIUM CSS STYLING
# =============================================

import streamlit as st
from config.constants import PREMIUM_COLORS

def load_premium_css():
    """Load premium CSS styling"""
    css = """
<style>
/* ===== ROOT & RESET ===== */
:root {
    --primary: #2563eb;
    --secondary: #7c3aed;
    --success: #22c55e;
    --warning: #f59e0b;
    --danger: #ef4444;
    --dark: #0a0e1a;
}

* {
    margin: 0;
    padding: 0;
    box-sizing: border-box;
}

/* ===== MAIN APP ===== */
.stApp {
    background: linear-gradient(135deg, #0a0e1a 0%, #111827 50%, #1a2332 100%);
    color: #e2e8f0;
    min-height: 100vh;
}

/* ===== SCROLLBAR (Premium) ===== */
::-webkit-scrollbar {
    width: 8px;
    height: 8px;
}

::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.05);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(135deg, #2563eb, #7c3aed);
    border-radius: 10px;
    box-shadow: 0 0 10px rgba(37, 99, 235, 0.3);
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(135deg, #1d4ed8, #6d28d9);
    box-shadow: 0 0 15px rgba(37, 99, 235, 0.5);
}

/* ===== HEADER (Premium Glass Morphism) ===== */
.main-header {
    background: linear-gradient(135deg, rgba(37, 99, 235, 0.08), rgba(124, 58, 237, 0.08));
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    padding: 35px 40px;
    border-radius: 24px;
    border: 1px solid rgba(255, 255, 255, 0.1);
    margin-bottom: 30px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}

.main-header::before {
    content: '';
    position: absolute;
    top: -50%;
    right: -20%;
    width: 400px;
    height: 400px;
    background: radial-gradient(circle, rgba(37, 99, 235, 0.15), transparent 70%);
    border-radius: 50%;
    pointer-events: none;
    animation: float 6s ease-in-out infinite;
}

@keyframes float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-20px); }
}

.main-title {
    font-size: 48px;
    font-weight: 800;
    background: linear-gradient(135deg, #60a5fa 0%, #a78bfa 50%, #818cf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -1px;
    position: relative;
    z-index: 1;
    text-shadow: 0 4px 20px rgba(96, 165, 250, 0.3);
}

.main-subtitle {
    color: #94a3b8;
    font-size: 15px;
    margin-top: 8px;
    position: relative;
    z-index: 1;
    letter-spacing: 0.5px;
}

/* ===== METRICS GRID ===== */
.metric-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 20px;
    margin-bottom: 30px;
}

.metric-card {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    transition: all 0.4s cubic-bezier(0.23, 1, 0.320, 1);
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(10px);
    cursor: pointer;
}

.metric-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: linear-gradient(135deg, rgba(37, 99, 235, 0.1), rgba(124, 58, 237, 0.1));
    opacity: 0;
    transition: opacity 0.4s ease;
    pointer-events: none;
}

.metric-card:hover {
    transform: translateY(-8px) scale(1.02);
    background: rgba(255, 255, 255, 0.08);
    border-color: rgba(37, 99, 235, 0.4);
    box-shadow: 0 12px 40px rgba(37, 99, 235, 0.25);
}

.metric-card:hover::before {
    opacity: 1;
}

.metric-icon {
    font-size: 28px;
    margin-bottom: 10px;
    animation: pulse 2s ease-in-out infinite;
}

.metric-value {
    font-size: 32px;
    font-weight: 700;
    background: linear-gradient(135deg, #60a5fa, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.metric-label {
    font-size: 12px;
    color: #94a3b8;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 8px;
    font-weight: 600;
}

/* ===== SIDEBAR ===== */
div[data-testid="stSidebar"] {
    background: rgba(17, 24, 39, 0.98);
    backdrop-filter: blur(30px);
    -webkit-backdrop-filter: blur(30px);
    border-right: 1px solid rgba(255, 255, 255, 0.08);
    padding: 25px 15px;
}

.sidebar-brand {
    text-align: center;
    padding: 20px 0 25px 0;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    margin-bottom: 25px;
}

.sidebar-brand .logo {
    font-size: 50px;
    margin-bottom: 10px;
    animation: bounce 3s ease-in-out infinite;
}

@keyframes bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-10px); }
}

.sidebar-brand .name {
    font-size: 24px;
    font-weight: 800;
    background: linear-gradient(135deg, #60a5fa, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.sidebar-brand .tagline {
    font-size: 12px;
    color: #94a3b8;
    margin-top: 5px;
    letter-spacing: 0.5px;
}

.status-indicator {
    background: rgba(34, 197, 94, 0.12);
    border: 1px solid rgba(34, 197, 94, 0.25);
    border-radius: 14px;
    padding: 14px 18px;
    margin: 20px 0;
    backdrop-filter: blur(10px);
}

.status-dot {
    display: inline-block;
    width: 10px;
    height: 10px;
    background: #22c55e;
    border-radius: 50%;
    animation: pulse 2s ease-in-out infinite;
    margin-right: 10px;
}

.status-text {
    color: #86efac;
    font-size: 13px;
    font-weight: 600;
}

/* ===== BUTTONS ===== */
.stButton > button {
    width: 100%;
    height: 52px;
    border-radius: 16px;
    background: linear-gradient(135deg, #2563eb 0%, #7c3aed 100%);
    color: white;
    font-size: 16px;
    font-weight: 700;
    border: none;
    transition: all 0.3s cubic-bezier(0.23, 1, 0.320, 1);
    position: relative;
    overflow: hidden;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

.stButton > button::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.15), transparent);
    transition: all 0.6s ease;
}

.stButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 12px 40px rgba(37, 99, 235, 0.4);
}

.stButton > button:hover::before {
    left: 100%;
}

.stButton > button:active {
    transform: translateY(-1px);
}

/* ===== INPUTS ===== */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(255, 255, 255, 0.1) !important;
    border-radius: 14px !important;
    color: white !important;
    padding: 14px 18px !important;
    font-size: 15px !important;
    transition: all 0.3s ease !important;
}

div[data-testid="stTextInput"] input:focus,
div[data-testid="stTextArea"] textarea:focus {
    border-color: #2563eb !important;
    box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.2) !important;
    background: rgba(255, 255, 255, 0.08) !important;
}

/* ===== RESPONSE CARD (Premium) ===== */
.response-card {
    background: rgba(255, 255, 255, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.08);
    border-radius: 24px;
    padding: 35px;
    margin: 25px 0;
    animation: slideUp 0.6s cubic-bezier(0.23, 1, 0.320, 1);
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(10px);
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.2);
}

.response-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    height: 4px;
    background: linear-gradient(90deg, #2563eb, #7c3aed, #2563eb);
    background-size: 200% 100%;
    animation: shimmer 3s ease-in-out infinite;
}

@keyframes shimmer {
    0% { background-position: -200% 0; }
    100% { background-position: 200% 0; }
}

@keyframes slideUp {
    from {
        opacity: 0;
        transform: translateY(30px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

.response-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 25px;
    flex-wrap: wrap;
    gap: 15px;
    padding-bottom: 15px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
}

.response-title {
    font-size: 22px;
    font-weight: 800;
    color: white;
}

.response-badge {
    background: rgba(124, 58, 237, 0.25);
    padding: 6px 16px;
    border-radius: 20px;
    font-size: 12px;
    color: #a78bfa;
    border: 1px solid rgba(124, 58, 237, 0.4);
    font-weight: 600;
}

.response-content {
    color: #e2e8f0;
    line-height: 1.8;
    font-size: 15px;
    white-space: pre-wrap;
}

.response-content h1, .response-content h2, .response-content h3 {
    color: white;
    margin-top: 25px;
    margin-bottom: 15px;
    font-weight: 700;
}

.response-content ul, .response-content ol {
    padding-left: 25px;
    margin: 15px 0;
}

.response-content li {
    margin: 8px 0;
}

.response-content code {
    background: rgba(255, 255, 255, 0.08);
    padding: 3px 10px;
    border-radius: 6px;
    font-size: 13px;
    color: #86efac;
}

.response-content pre {
    background: rgba(0, 0, 0, 0.4);
    padding: 18px;
    border-radius: 12px;
    overflow-x: auto;
    margin: 15px 0;
    border: 1px solid rgba(255, 255, 255, 0.1);
}

/* ===== CHAT BUBBLES ===== */
.chat-user {
    background: rgba(37, 99, 235, 0.2);
    border-left: 4px solid #2563eb;
    padding: 14px 18px;
    border-radius: 14px 14px 14px 4px;
    margin: 12px 0;
}

.chat-nova {
    background: rgba(124, 58, 237, 0.15);
    border-right: 4px solid #7c3aed;
    padding: 14px 18px;
    border-radius: 14px 14px 4px 14px;
    margin: 12px 0;
}

/* ===== FOOTER ===== */
.footer {
    text-align: center;
    padding: 40px 20px 25px;
    border-top: 1px solid rgba(255, 255, 255, 0.08);
    margin-top: 50px;
}

.footer-links {
    display: flex;
    justify-content: center;
    gap: 30px;
    flex-wrap: wrap;
    margin-bottom: 15px;
}

.footer-links span {
    color: #64748b;
    font-size: 13px;
    font-weight: 600;
}

.footer-links .highlight {
    color: #60a5fa;
}

.footer-copy {
    color: #475569;
    font-size: 12px;
    margin-top: 10px;
}

/* ===== RESPONSIVE ===== */
@media (max-width: 1024px) {
    .metric-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

@media (max-width: 768px) {
    .metric-grid {
        grid-template-columns: 1fr;
    }
    
    .main-title {
        font-size: 32px;
    }
    
    .main-header {
        padding: 25px;
    }
}

</style>
"""
    st.markdown(css, unsafe_allow_html=True)

# Load CSS on import
load_premium_css()
