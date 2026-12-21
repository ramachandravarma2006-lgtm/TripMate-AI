from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from backend.graph import tripmate_graph

app = FastAPI(title="TripMate AI")

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


class TravelRequest(BaseModel):
    source: str
    destination: str
    days: int
    budget: float
    travelers: int


@app.get("/")
def home():
    return {
        "message": "Welcome to TripMate AI!",
        "status": "Running successfully"
    }


@app.post("/plan-trip")
def plan_trip(trip: TravelRequest):

    result = tripmate_graph.invoke({
        "source": trip.source,
        "destination": trip.destination,
        "days": trip.days,
        "budget": trip.budget,
        "travelers": trip.travelers,
        "flight_details": "",
        "hotel_details": "",
        "itinerary": "",
        "expense_report": ""
    })

    return {
        "message": "Trip planned successfully!",
        "flight_details": result["flight_details"],
        "hotel_details": result["hotel_details"],
        "itinerary": result["itinerary"],
        "expense_report": result["expense_report"]
    }

