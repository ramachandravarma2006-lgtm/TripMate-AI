# cSpell:ignore GROQ

import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from pydantic import SecretStr

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0.3,
    api_key=SecretStr(groq_api_key) if groq_api_key else None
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