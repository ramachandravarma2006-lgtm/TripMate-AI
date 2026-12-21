from typing import TypedDict
from langgraph.graph import StateGraph, START, END

from backend.agents.flight_agent import flight_agent
from backend.agents.hotel_agent import hotel_agent
from backend.agents.itinerary_agent import itinerary_agent
from backend.agents.expense_agent import expense_agent


class TripState(TypedDict):
    source: str
    destination: str
    days: int
    budget: float
    travelers: int
    flight_details: str
    hotel_details: str
    itinerary: str
    expense_report: str


def run_flight(state: TripState):
    return {
        "flight_details": flight_agent(
            state["source"],
            state["destination"],
            state["budget"]
        )
    }


def run_hotel(state: TripState):
    return {
        "hotel_details": hotel_agent(
            state["destination"],
            state["budget"],
            state["days"],
            state["travelers"]
        )
    }


def run_itinerary(state: TripState):
    return {
        "itinerary": itinerary_agent(
            state["destination"],
            state["days"],
            state["budget"]
        )
    }


def run_expense(state: TripState):
    return {
        "expense_report": expense_agent(
            state["budget"],
            state["days"],
            state["travelers"]
        )
    }


workflow = StateGraph(TripState)

workflow.add_node("flight", run_flight)
workflow.add_node("hotel", run_hotel)
workflow.add_node("itinerary", run_itinerary)
workflow.add_node("expense", run_expense)

for agent in ("flight", "hotel", "itinerary", "expense"):
    workflow.add_edge(START, agent)
    workflow.add_edge(agent, END)

tripmate_graph = workflow.compile()