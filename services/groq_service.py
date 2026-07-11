# =============================================
# GROQ AI SERVICE
# =============================================

from groq import Groq
import time
from config.settings import settings
from config.constants import *

class GroqService:
    """Premium Groq API service with retry logic and error handling"""
    
    def __init__(self):
        self.client = None
        self.model = GROQ_MODEL
        self.initialize()
    
    def initialize(self):
        """Initialize Groq client"""
        try:
            self.client = Groq(api_key=settings.groq_api_key)
            # Test the connection
            _ = self.client.models.list()
            return True, None
        except Exception as e:
            return False, str(e)
    
    def generate_response(self, prompt: str, temperature: float = 0.7) -> tuple:
        """
        Generate response with retry logic and timeout handling
        
        Args:
            prompt: The prompt to send to Groq
            temperature: Model temperature (0-1)
        
        Returns:
            tuple: (response_text, error_message)
        """
        for attempt in range(MAX_RETRIES):
            try:
                message = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {
                            "role": "system",
                            "content": "You are Nova, a premium AI learning companion. Provide detailed, educational responses tailored to the user's learning style and difficulty level."
                        },
                        {
                            "role": "user",
                            "content": prompt
                        }
                    ],
                    temperature=temperature,
                    max_tokens=4096,
                    top_p=0.95
                )
                
                if message and message.choices and len(message.choices) > 0:
                    response_text = message.choices[0].message.content
                    if response_text:
                        return response_text, None
                    else:
                        return None, "Empty response from model"
                else:
                    return None, "No response received from model"
                    
            except Exception as e:
                error_msg = str(e)
                
                # Check for specific errors
                if "429" in error_msg or "rate_limit" in error_msg.lower():
                    return None, "⚠️ Rate limit exceeded. Please try again in a moment."
                elif "401" in error_msg or "unauthorized" in error_msg.lower():
                    return None, "❌ Invalid API key. Check your GROQ_API_KEY credentials."
                elif "model" in error_msg.lower() or "not found" in error_msg.lower():
                    return None, "❌ Model not found. Try a different model."
                elif "timeout" in error_msg.lower():
                    return None, "⏱️ Request timeout. Please try again."
                
                if attempt == MAX_RETRIES - 1:
                    return None, f"Error: {error_msg}"
                
                # Exponential backoff
                wait_time = 2 ** attempt
                time.sleep(wait_time)
        
        return None, "Max retries exceeded"
    
    def is_available(self) -> bool:
        """Check if service is available"""
        return self.client is not None

# Global service instance
groq_service = GroqService()
