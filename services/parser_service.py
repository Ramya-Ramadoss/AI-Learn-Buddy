# =============================================
# RESPONSE PARSER SERVICE
# =============================================

import re
from typing import Dict, List, Tuple

class ParserService:
    """Parse and enhance AI responses"""
    
    @staticmethod
    def parse_response(response: str, activity_type: str) -> str:
        """Parse and format response based on activity type"""
        
        if not response:
            return "No response received."
        
        # Add appropriate formatting based on activity
        if activity_type == "Generate Quiz":
            return ParserService._format_quiz(response)
        elif activity_type == "Flashcards":
            return ParserService._format_flashcards(response)
        elif activity_type == "Interview Questions":
            return ParserService._format_interview(response)
        else:
            return ParserService._format_general(response)
    
    @staticmethod
    def _format_quiz(response: str) -> str:
        """Format quiz responses with better styling"""
        # Add visual separators
        response = response.replace("Q1:", "---\n🎯 **Q1:**")
        response = response.replace("Q2:", "\n---\n🎯 **Q2:**")
        response = response.replace("Q3:", "\n---\n🎯 **Q3:**")
        response = response.replace("Q4:", "\n---\n🎯 **Q4:**")
        response = response.replace("Q5:", "\n---\n🎯 **Q5:**")
        
        response = response.replace("**Correct Answer:**", "✅ **Correct Answer:**")
        response = response.replace("**Explanation:**", "📝 **Explanation:**")
        
        return response + "\n---"
    
    @staticmethod
    def _format_flashcards(response: str) -> str:
        """Format flashcard responses"""
        response = response.replace("Flashcard", "📇 **Flashcard**")
        response = response.replace("**Front:**", "🔹 **Front:**")
        response = response.replace("**Back:**", "🔸 **Back:**")
        response = response.replace("**Tip:**", "💡 **Tip:**")
        
        return response
    
    @staticmethod
    def _format_interview(response: str) -> str:
        """Format interview question responses"""
        response = response.replace("**Question**", "📝 **Question**")
        response = response.replace("**Expected Answer**", "💡 **Expected Answer**")
        response = response.replace("**Follow-up**", "🔍 **Follow-up**")
        response = response.replace("**Evaluation Criteria**", "⭐ **Evaluation Criteria**")
        
        return response
    
    @staticmethod
    def _format_general(response: str) -> str:
        """Format general responses with markdown enhancements"""
        # Add more visual appeal
        response = response.replace("###", "### 📌")
        response = response.replace("##", "## 🎯")
        response = response.replace("# ", "# 🎓 ")
        
        return response
    
    @staticmethod
    def extract_sections(response: str) -> Dict[str, str]:
        """Extract main sections from response"""
        sections = {}
        
        # Try to identify key sections
        lines = response.split('\n')
        current_section = "content"
        current_content = []
        
        for line in lines:
            if line.startswith('#'):
                if current_content:
                    sections[current_section] = '\n'.join(current_content)
                current_section = line.strip('#').strip()
                current_content = []
            else:
                current_content.append(line)
        
        if current_content:
            sections[current_section] = '\n'.join(current_content)
        
        return sections
    
    @staticmethod
    def count_words(text: str) -> int:
        """Count words in text"""
        return len(text.split())
    
    @staticmethod
    def estimate_reading_time(text: str, words_per_minute: int = 200) -> float:
        """Estimate reading time in minutes"""
        word_count = ParserService.count_words(text)
        return round(word_count / words_per_minute, 1)

# Global service instance
parser_service = ParserService()
