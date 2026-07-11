# =============================================
# HELPER FUNCTIONS
# =============================================

import streamlit as st
from typing import Optional

def show_error(message: str, title: str = "Error"):
    """Show formatted error message"""
    st.error(f"❌ **{title}:** {message}")

def show_success(message: str, title: str = "Success"):
    """Show formatted success message"""
    st.success(f"✅ **{title}:** {message}")

def show_info(message: str, title: str = "Info"):
    """Show formatted info message"""
    st.info(f"ℹ️ **{title}:** {message}")

def show_warning(message: str, title: str = "Warning"):
    """Show formatted warning message"""
    st.warning(f"⚠️ **{title}:** {message}")

def format_response_for_display(response: str, max_length: Optional[int] = None) -> str:
    """Format response for display"""
    if max_length and len(response) > max_length:
        return response[:max_length] + "...\n\n[Response truncated]"
    return response

def get_response_stats(response: str) -> dict:
    """Get statistics about response"""
    words = len(response.split())
    lines = len(response.split('\n'))
    chars = len(response)
    
    return {
        "words": words,
        "lines": lines,
        "characters": chars,
        "paragraphs": response.count('\n\n') + 1
    }

def format_activity_name(activity: str) -> str:
    """Format activity name for display"""
    return activity.replace("_", " ").title()

def get_activity_emoji(activity: str) -> str:
    """Get emoji for activity"""
    emojis = {
        "Explain Concept": "📚",
        "Real-Life Example": "🌍",
        "Generate Quiz": "🎯",
        "Evaluate Answer": "✅",
        "Ask Anything": "❓",
        "Study Plan": "📅",
        "Flashcards": "📇",
        "Interview Questions": "💼"
    }
    return emojis.get(activity, "⭐")
