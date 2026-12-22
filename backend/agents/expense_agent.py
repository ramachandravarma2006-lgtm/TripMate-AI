from backend.agents.llm import get_llm


def expense_agent(budget, days, travelers):
    prompt = f"""
    You are an AI Expense Manager.

    Budget: Rs.{budget}
    Days: {days}
    Travelers: {travelers}

    Prepare an expense breakdown for transportation, hotels, food,
    sightseeing, shopping, and emergency funds.
    Calculate total estimated expenses and remaining budget.
    """

    llm = get_llm(temperature=0.2)
    response = llm.invoke(prompt)
    return response.content