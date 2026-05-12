from fastapi import APIRouter

from app.models.schemas import ChatRequest, ChatResponse
from app.services.recommendation import recommend

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):

    latest_message = request.messages[-1].content.lower()

    # First interaction → ask clarification
    if len(request.messages) == 1:
        return {
            "reply": "What seniority level are you hiring for?",
            "recommendations": [],
            "end_of_conversation": False
        }

    # Build simple context
    context = {
        "role": latest_message,

        "needs_personality": (
            "communication" in latest_message
            or "stakeholder" in latest_message
            or "personality" in latest_message
            or "leadership" in latest_message
        ),

        "needs_cognitive": (
            "aptitude" in latest_message
            or "reasoning" in latest_message
            or "cognitive" in latest_message
            or "problem solving" in latest_message
        ),
    }

    # Get recommendations
    recommendations = recommend(context)

    # If no results found
    if not recommendations:
        return {
            "reply": "I could not find suitable assessments.",
            "recommendations": [],
            "end_of_conversation": True
        }

    # Final response
    return {
        "reply": "Here are recommended SHL assessments.",
        "recommendations": recommendations,
        "end_of_conversation": True
    }