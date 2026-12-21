import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq


project_root = Path(__file__).resolve().parent.parent.parent
for env_path in (project_root / ".env", project_root / ".venv" / ".env"):
    if env_path.is_file():
        load_dotenv(dotenv_path=env_path)
        break

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.2,
    api_key=os.getenv("GROQ_API_KEY"),
)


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

    response = llm.invoke(prompt)
    return response.content