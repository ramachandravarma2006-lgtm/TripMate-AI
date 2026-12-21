from backend.agents.flight_agent import flight_agent
from backend.agents.hotel_agent import hotel_agent
from backend.agents.itinerary_agent import itinerary_agent
from backend.agents.expense_agent import expense_agent


def coordinator(source, destination, days, budget, travelers):

    print("TripMate AI: Starting travel planning...")

    print("Flight Agent working...")
    flight = flight_agent(source, destination, budget)

    print("Hotel Agent working...")
    hotel = hotel_agent(destination, budget, days, travelers)

    print("Itinerary Agent working...")
    itinerary = itinerary_agent(destination, days, budget)

    print("Expense Agent working...")
    expense = expense_agent(budget, days, travelers)

    return {
        "flight_details": flight,
        "hotel_details": hotel,
        "itinerary": itinerary,
        "expense_report": expense
    }