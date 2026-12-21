import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pydantic import SecretStr

project_root = Path(__file__).resolve().parent
for env_path in (project_root / ".env", project_root / ".venv" / ".env"):
    if env_path.is_file():
        load_dotenv(dotenv_path=env_path)
        break

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.5,
    api_key=SecretStr(os.getenv("GROQ_API_KEY", ""))
)

def itinerary_agent(destination, days, budget):

    prompt = f"""
    You are an AI Travel Itinerary Planner.

    Destination: {destination}
    Days: {days}
    Budget: Rs.{budget}

    Create a day-wise travel plan.

    Include:
    - Morning activities
    - Afternoon activities
    - Evening activities
    - Tourist attractions
    - Food recommendations
    - Estimated expenses
    """

    response = llm.invoke(prompt)

    return response.content