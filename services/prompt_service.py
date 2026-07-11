# =============================================
# PROMPT ENGINEERING SERVICE
# =============================================

from config.constants import *

class PromptService:
    """Premium prompt engineering and construction"""
    
    BASE_CONTEXT = """
You are Nova, a world-class AI tutor with expertise in making complex topics simple.
You have a warm, encouraging teaching style that motivates students.
Always format responses with proper markdown, clear sections, and emoji indicators.
"""
    
    @staticmethod
    def build_prompt(activity: str, topic: str, student_answer: str = "", 
                     difficulty: str = "Intermediate", learning_style: str = "Visual",
                     explanation_length: str = "Medium", include_tips: bool = True) -> str:
        """Build optimized prompt based on activity type"""
        
        tips_section = PromptService._get_tips_section() if include_tips else ""
        
        prompts = {
            "Explain Concept": PromptService._explain_concept_prompt(topic, difficulty, learning_style, explanation_length, tips_section),
            "Real-Life Example": PromptService._real_life_example_prompt(topic, difficulty, learning_style, tips_section),
            "Generate Quiz": PromptService._generate_quiz_prompt(topic, difficulty, learning_style),
            "Evaluate Answer": PromptService._evaluate_answer_prompt(topic, student_answer),
            "Ask Anything": PromptService._ask_anything_prompt(topic, difficulty, learning_style, explanation_length, tips_section),
            "Study Plan": PromptService._study_plan_prompt(topic, difficulty, learning_style, tips_section),
            "Flashcards": PromptService._flashcards_prompt(topic, difficulty, learning_style),
            "Interview Questions": PromptService._interview_prompt(topic, difficulty, learning_style)
        }
        
        return prompts.get(activity, "")
    
    @staticmethod
    def _get_tips_section():
        return """
📚 **BONUS LEARNING TIPS:**
• 💡 Learning Tips: Practical advice for understanding
• 🔄 Revision Techniques: How to review effectively
• 🧠 Memory Tricks: Mnemonics and associations
• ⚠️ Common Mistakes: What to watch out for
• 🎯 Study Hacks: Pro techniques for mastery
"""
    
    @staticmethod
    def _explain_concept_prompt(topic, difficulty, learning_style, length, tips):
        return f"""{PromptService.BASE_CONTEXT}

🎯 **TASK:** Explain **{topic}** in a simple, beginner-friendly way

📊 **PARAMETERS:**
• Difficulty: {difficulty}
• Learning Style: {learning_style}
• Explanation Length: {length}

✅ **REQUIREMENTS:**
1. 🎣 Start with an engaging hook that captures attention
2. 📖 Use clear headings, subheadings, and visual separators
3. 🔗 Break down complex ideas into step-by-step chunks
4. 🌍 Provide 2-3 real-world applications
5. 📌 Highlight key takeaways in clear boxes
6. ⚠️ Address 2-3 common misconceptions
7. 🎬 End with a memorable summary or analogy

{tips}

💡 **FORMAT:** Use markdown with emojis, bold text, lists, and code blocks for clarity.
Make it engaging, not academic!
"""
    
    @staticmethod
    def _real_life_example_prompt(topic, difficulty, learning_style, tips):
        return f"""{PromptService.BASE_CONTEXT}

🎯 **TASK:** Teach **{topic}** through ONE vivid, memorable real-world example

📊 **PARAMETERS:**
• Difficulty: {difficulty}
• Learning Style: {learning_style}

✅ **STRUCTURE:**
1. 🎬 Set up a relatable, engaging scenario
2. 🔗 Connect EVERY aspect to {topic}
3. 💭 Explain WHY this example perfectly illustrates the concept
4. 💡 Show what we learn and how to apply it
5. 🎯 Include practical takeaways

{tips}

💡 Make it vivid, unforgettable, and easy to reference later!
"""
    
    @staticmethod
    def _generate_quiz_prompt(topic, difficulty, learning_style):
        return f"""{PromptService.BASE_CONTEXT}

🎯 **TASK:** Create exactly FIVE challenging questions on **{topic}**

📊 **PARAMETERS:**
• Difficulty: {difficulty}
• Learning Style: {learning_style}
• Question Type: Multiple-choice (A, B, C, D)

✅ **FOR EACH QUESTION:**

**Q1: [Question Title]**
A. [Option]
B. [Option]
C. [Option]
D. [Option]
✅ **Answer:** [Letter]
📝 **Explanation:** [Why correct, what's wrong with others]

✅ **REQUIREMENTS:**
• Make questions progressively harder
• Mix conceptual and application-based questions
• Ensure only ONE clear correct answer
• Provide clear explanations for each answer

💡 **DIFFICULTY PROGRESSION:** Easy → Medium → Hard
"""
    
    @staticmethod
    def _evaluate_answer_prompt(topic, student_answer):
        if not student_answer:
            return "Please provide a student's answer to evaluate."
        
        return f"""{PromptService.BASE_CONTEXT}

🎯 **TASK:** Provide comprehensive feedback on this student answer about **{topic}**

📝 **STUDENT'S ANSWER:**
---
{student_answer}
---

✅ **EVALUATION STRUCTURE:**

⭐ **SCORE:** X/10 with detailed justification
✅ **STRENGTHS:** What the student got right (with praise)
❌ **AREAS FOR IMPROVEMENT:** Specific gaps and misconceptions
📘 **MODEL ANSWER:** What an excellent answer looks like
🎯 **ACTIONABLE TIPS:** 3-5 specific steps to improve

💡 **TONE:** Be encouraging, constructive, and supportive!
Focus on growth and learning, not criticism.
"""
    
    @staticmethod
    def _study_plan_prompt(topic, difficulty, learning_style, tips):
        return f"""{PromptService.BASE_CONTEXT}

🎯 **TASK:** Create a comprehensive, actionable study plan for **{topic}**

📊 **PARAMETERS:**
• Difficulty: {difficulty}
• Learning Style: {learning_style}

✅ **INCLUDE:**
📅 **4-Week Roadmap** with weekly goals
📚 **Daily Schedule** (2-3 hours per day)
🎯 **Milestones** to track progress
📖 **Resource Recommendations** (books, videos, websites)
✅ **Daily Checklists** for self-assessment
🔄 **Review Sessions** and reinforcement schedule

{tips}

💡 Make it realistic, actionable, and motivating!
"""
    
    @staticmethod
    def _flashcards_prompt(topic, difficulty, learning_style):
        return f"""{PromptService.BASE_CONTEXT}

🎯 **TASK:** Create 10 premium flashcards for **{topic}**

📊 **PARAMETERS:**
• Difficulty: {difficulty}
• Learning Style: {learning_style}

✅ **FORMAT FOR EACH CARD:**

---
**Flashcard 1**
🔹 **Front (Question):** [Key concept/question]
🔸 **Back (Answer):** [Concise explanation]
💡 **Memory Aid:** [Mnemonic or association]
---

✅ **REQUIREMENTS:**
• Cover key definitions, concepts, and facts
• Make front side concise (1-2 lines max)
• Make back side comprehensive but scannable
• Include practical memory tricks
• Progress from basic to advanced

💡 Design for active recall and spaced repetition!
"""
    
    @staticmethod
    def _interview_prompt(topic, difficulty, learning_style):
        return f"""{PromptService.BASE_CONTEXT}

🎯 **TASK:** Generate 10 professional interview questions on **{topic}**

📊 **PARAMETERS:**
• Difficulty: {difficulty}
• Learning Style: {learning_style}

✅ **STRUCTURE:**

🔹 **3 BASIC QUESTIONS** (Foundational knowledge)
**Q1:** [Question]
💡 **Expected Answer:** [Key points]
🔍 **Follow-up:** [Probe question]

🔸 **4 INTERMEDIATE QUESTIONS** (Application skills)
[Same format]

🔹 **3 ADVANCED QUESTIONS** (Expert level)
[Same format]

✅ **EACH QUESTION INCLUDES:**
• Clear, professional phrasing
• Expected answer with key points
• Follow-up questions to assess depth
• Evaluation criteria

💡 Make questions realistic for job interviews in this field!
"""
    
    @staticmethod
    def _ask_anything_prompt(topic, difficulty, learning_style, length, tips):
        return f"""{PromptService.BASE_CONTEXT}

🎯 **TASK:** Answer this question thoroughly and professionally

❓ **QUESTION:** {topic}

📊 **PARAMETERS:**
• Difficulty: {difficulty}
• Learning Style: {learning_style}
• Length: {length}

✅ **STRUCTURE:**
1. 📌 Direct answer upfront
2. 📖 Detailed explanation with context
3. 💡 Practical examples (2-3)
4. 🎯 Key takeaways
5. 📚 Additional resources or next steps

{tips}

💡 Make it clear, comprehensive, and immediately useful!
"""

# Global service instance
prompt_service = PromptService()
