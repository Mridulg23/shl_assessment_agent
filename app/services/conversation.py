import re


def extract_context(messages):
    text = " ".join([m.content for m in messages if m.role == "user"])

    context = {
        "role": None,
        "seniority": None,
        "needs_personality": False,
        "needs_cognitive": False,
    }

    lowered = text.lower()

    if "java" in lowered:
        context["role"] = "java developer"

    if "python" in lowered:
        context["role"] = "python developer"

    if "stakeholder" in lowered:
        context["needs_personality"] = True

    if "aptitude" in lowered or "cognitive" in lowered:
        context["needs_cognitive"] = True

    if "mid" in lowered or "4 years" in lowered:
        context["seniority"] = "mid"

    if "senior" in lowered:
        context["seniority"] = "senior"

    return context



def needs_clarification(context):
    if context["role"] is None:
        return True

    if context["seniority"] is None:
        return True

    return False