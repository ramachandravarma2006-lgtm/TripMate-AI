import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pydantic import SecretStr

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    api_key=SecretStr(os.getenv("GROQ_API_KEY") or "")
)

def expense_agent(budget, days, travelers):

    prompt = f"""
    You are an AI Expense Manager.

    Budget: Rs.{budget}
    Days: {days}
    Travelers: {travelers}

    Prepare an expense breakdown for:
    - Transportation
    - Hotels
    - Food
    - Sightseeing
    - Shopping
    - Emergency funds

    Calculate total estimated expenses and remaining budget.
    """

    response = llm.invoke(prompt)

    return response.content