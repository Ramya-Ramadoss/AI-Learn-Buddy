# =============================================
# APPLICATION SETTINGS
# =============================================

import os
from dotenv import load_dotenv
from config.constants import *

class Settings:
    """Central configuration management"""
    
    def __init__(self):
        load_dotenv()
        self.groq_api_key = os.getenv("GROQ_API_KEY")
        self.debug_mode = os.getenv("DEBUG_MODE", "False").lower() == "true"
        self.log_level = os.getenv("LOG_LEVEL", "INFO")
    
    def validate(self):
        """Validate all settings"""
        if not self.groq_api_key:
            raise ValueError("GROQ_API_KEY not found in .env file")
        return True
    
    def get_api_config(self):
        """Get API configuration"""
        return {
            "api_key": self.groq_api_key,
            "model": GROQ_MODEL,
            "timeout": API_TIMEOUT,
            "max_retries": MAX_RETRIES
        }

# Global settings instance
settings = Settings()
