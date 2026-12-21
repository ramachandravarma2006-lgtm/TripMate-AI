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
    temperature=0.3,
    api_key=os.getenv("GROQ_API_KEY"),
)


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

    response = llm.invoke(prompt)
    return response.content