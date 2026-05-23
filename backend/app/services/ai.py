import logging
from app.models.schemas import IntentOutput

logger = logging.getLogger(__name__)

async def classify_intent(message: str) -> IntentOutput:
    """
    Since we are leaving the OpenAI API key blank for the demo, 
    we will just immediately use the deterministic fallback logic.
    """
    logger.warning("No OpenAI API key found. Using fallback mock logic.")
    
    msg_lower = message.lower()
    if "buy" in msg_lower or "pricing" in msg_lower or "enterprise" in msg_lower:
        return IntentOutput(intent="sales_enquiry", confidence=0.92)
    elif "help" in msg_lower or "broken" in msg_lower:
        return IntentOutput(intent="support_request", confidence=0.88)
    
    return IntentOutput(intent="general_inquiry", confidence=0.50)