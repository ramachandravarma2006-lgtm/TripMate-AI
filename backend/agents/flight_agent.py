from backend.agents.llm import get_llm


def flight_agent(source, destination, budget):
    prompt = f"""
    You are an AI Flight Agent.

    Source: {source}
    Destination: {destination}
    Budget: Rs.{budget}

    Suggest suitable flight options and estimated prices.
    Include travel tips.
    Clearly mention that prices are estimates, not live prices.
    """

    llm = get_llm(temperature=0.3)
    response = llm.invoke(prompt)
    return response.content