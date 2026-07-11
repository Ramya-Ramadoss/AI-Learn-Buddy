# =============================================
# CONSTANTS AND CONFIGURATION
# =============================================

# API Configuration
GROQ_MODEL = "mixtral-8x7b-32768"
API_TIMEOUT = 30
MAX_RETRIES = 3

# Model Configuration
SUPPORTED_MODELS = {
    "mixtral-8x7b-32768": {
        "name": "Mixtral 8x7B (Fast)",
        "speed": "⚡⚡⚡ Fast",
        "cost": "💰 Free tier available"
    },
    "llama2-70b-4096": {
        "name": "Llama 2 70B",
        "speed": "⚡⚡ Balanced",
        "cost": "💰 Free tier available"
    }
}

# Activity Types
ACTIVITIES = [
    "Explain Concept",
    "Real-Life Example",
    "Generate Quiz",
    "Evaluate Answer",
    "Ask Anything",
    "Study Plan",
    "Flashcards",
    "Interview Questions"
]

ACTIVITY_ICONS = {
    "Explain Concept": "book",
    "Real-Life Example": "globe",
    "Generate Quiz": "patch-question",
    "Evaluate Answer": "clipboard-check",
    "Ask Anything": "chat-dots",
    "Study Plan": "calendar-check",
    "Flashcards": "card-list",
    "Interview Questions": "chat-question"
}

# Difficulty Levels
DIFFICULTY_LEVELS = ["Beginner", "Intermediate", "Advanced"]

# Learning Styles
LEARNING_STYLES = ["Visual", "Practical", "Exam-Oriented", "Conceptual"]

# Explanation Lengths
EXPLANATION_LENGTHS = ["Short", "Medium", "Detailed"]

# Themes
PREMIUM_COLORS = {
    "primary": "#2563eb",
    "secondary": "#7c3aed",
    "success": "#22c55e",
    "warning": "#f59e0b",
    "danger": "#ef4444",
    "dark_bg": "#0a0e1a",
    "card_bg": "rgba(255,255,255,0.04)",
    "text": "#e2e8f0",
    "text_muted": "#94a3b8"
}

# Session Configuration
SESSION_DEFAULTS = {
    "history": [],
    "last_response": "",
    "chat_history": [],
    "total_sessions": 0,
    "quiz_count": 0,
    "chat_mode": False
}

# UI Configuration
PAGE_CONFIG = {
    "page_title": "🎓 Nova AI Learning Buddy - Premium Edition",
    "page_icon": "🎓",
    "layout": "wide",
    "initial_sidebar_state": "expanded"
}

# Features
FEATURES = [
    "✔ AI Tutor",
    "✔ Quiz Generator",
    "✔ Feedback",
    "✔ Study Plans",
    "✔ Flashcards",
    "✔ Interview Prep"
]

# Text Content
BRAND_NAME = "Nova"
BRAND_TAGLINE = "Your Premium AI Learning Companion"
APP_VERSION = "3.0 Premium"
APP_SUBTITLE = "Learn Anything with AI • Explain • Examples • Quiz • Feedback • Ask Anything"

# History Configuration
HISTORY_LIMIT = 5
RESPONSE_PREVIEW_LENGTH = 500

# Export Configuration
EXPORT_FORMATS = ["JSON", "TXT", "CSV"]

# Rate Limiting
RATE_LIMIT_REQUESTS = 20
RATE_LIMIT_WINDOW = 60  # seconds
