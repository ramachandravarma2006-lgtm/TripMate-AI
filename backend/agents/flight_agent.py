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

    response = llm.invoke(prompt)
    return response.content