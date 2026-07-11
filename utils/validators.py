# =============================================
# VALIDATORS
# =============================================

def validate_api_key(api_key: str) -> bool:
    """Validate API key format"""
    if not api_key:
        return False
    return len(api_key) > 10

def validate_topic(topic: str) -> tuple:
    """Validate topic input"""
    if not topic or len(topic.strip()) == 0:
        return False, "Please enter a topic"
    
    if len(topic) > 500:
        return False, "Topic too long (max 500 characters)"
    
    return True, "Valid"

def validate_student_answer(answer: str) -> tuple:
    """Validate student answer"""
    if not answer or len(answer.strip()) == 0:
        return False, "Please enter an answer"
    
    if len(answer) > 5000:
        return False, "Answer too long (max 5000 characters)"
    
    return True, "Valid"

def validate_activity(activity: str) -> bool:
    """Validate activity type"""
    from config.constants import ACTIVITIES
    return activity in ACTIVITIES

def validate_difficulty(difficulty: str) -> bool:
    """Validate difficulty level"""
    from config.constants import DIFFICULTY_LEVELS
    return difficulty in DIFFICULTY_LEVELS
