
from fastapi import APIRouter
from backend.services.profile_services import generate_profile

router = APIRouter(prefix="/analytics")

@router.get("/{user_id}")
def get_profile(user_id: str):
    profile = generate_profile(user_id)

    # Simple smart feedback
    feedback = []

    if profile["accuracy"] < 0.5:
        feedback.append("Focus on understanding concepts deeply")

    if profile["avg_time"] > 60:
        feedback.append("You're slow — try timed practice")

    if profile["error_distribution"]["conceptual"] > 0.5:
        feedback.append("Major issue: conceptual clarity")

    return {
        "profile": profile,
        "feedback": feedback
    }