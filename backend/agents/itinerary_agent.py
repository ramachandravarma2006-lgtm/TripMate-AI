from backend.agents.llm import get_llm


def itinerary_agent(destination, days, budget):
    prompt = f"""
    You are an AI Travel Itinerary Planner.

    Destination: {destination}
    Days: {days}
    Budget: Rs.{budget}

    Create a day-wise travel plan.
    Include morning, afternoon, and evening activities,
    tourist attractions, food recommendations, and estimated expenses.
    """

    llm = get_llm(temperature=0.5)
    response = llm.invoke(prompt)
    return response.content