def choose_agent(intent):
    """
    Decide which agent should handle the user's request.
    """

    if intent == "recommendation":
        return "search"

    elif intent == "compare":
        return "comparison"

    elif intent == "price_check":
        return "price"

    return "general"