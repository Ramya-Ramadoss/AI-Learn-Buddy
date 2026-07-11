# =============================================
# GEMINI AI SERVICE
# =============================================

import google.generativeai as genai
import time
from config.settings import settings
from config.constants import *

class GeminiService:
    """Premium Gemini API service with retry logic and error handling"""
    
    def __init__(self):
        self.model = None
        self.initialize()
    
    def initialize(self):
        """Initialize Gemini model"""
        try:
            genai.configure(api_key=settings.gemini_api_key)
            self.model = genai.GenerativeModel(GEMINI_MODEL)
            return True, None
        except Exception as e:
            return False, str(e)
    
    def generate_response(self, prompt: str, temperature: float = 0.7) -> tuple:
        """
        Generate response with retry logic and timeout handling
        
        Args:
            prompt: The prompt to send to Gemini
            temperature: Model temperature (0-1)
        
        Returns:
            tuple: (response_text, error_message)
        """
        for attempt in range(MAX_RETRIES):
            try:
                response = self.model.generate_content(
                    prompt,
                    generation_config={
                        "temperature": temperature,
                        "max_output_tokens": 4096,
                        "top_p": 0.95
                    }
                )
                
                if response and response.text:
                    return response.text, None
                else:
                    return None, "Empty response from model"
                    
            except Exception as e:
                error_msg = str(e)
                
                # Check for specific errors
                if "429" in error_msg:
                    return None, "⚠️ Quota exceeded. Please try again later."
                elif "401" in error_msg:
                    return None, "❌ Invalid API key. Check your credentials."
                elif "404" in error_msg:
                    return None, "❌ Model not found. Try a different model."
                
                if attempt == MAX_RETRIES - 1:
                    return None, f"Error: {error_msg}"
                
                # Exponential backoff
                wait_time = 2 ** attempt
                time.sleep(wait_time)
        
        return None, "Max retries exceeded"
    
    def is_available(self) -> bool:
        """Check if service is available"""
        return self.model is not None

# Global service instance
gemini_service = GeminiService()
