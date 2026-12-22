from backend.agents.llm import get_llm


def hotel_agent(destination, budget, days, travelers):
    prompt = f"""
    You are an AI Hotel Recommendation Agent.

    Destination: {destination}
    Total Budget: Rs.{budget}
    Number of Days: {days}
    Number of Travelers: {travelers}

    Recommend three types of accommodation:
    1. Budget hotels
    2. Mid-range hotels
    3. Premium hotels

    Include estimated price per night, accommodation features,
    estimated total accommodation cost, and money-saving tips.
    Do not invent verified hotel availability.
    Clearly mention that prices are estimates.
    """

    llm = get_llm(temperature=0.3)
    response = llm.invoke(prompt)
    return response.content