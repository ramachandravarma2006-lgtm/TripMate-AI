import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Ensure project root is on sys.path when run directly (e.g. `python backend/main.py`)
if __package__ is None or __package__ == "":
    project_root = Path(__file__).resolve().parent.parent
    if str(project_root) not in sys.path:
        sys.path.insert(0, str(project_root))

from backend.agents.llm import get_api_key
from backend.graph import tripmate_graph

app = FastAPI(title="TripMate AI")

# Allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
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
        "status": "Running successfully",
        "groq_api_key_configured": bool(get_api_key()),
    }


@app.post("/plan-trip")
def plan_trip(trip: TravelRequest):
    if not get_api_key():
        raise HTTPException(
            status_code=500,
            detail=(
                "GROQ_API_KEY is not configured. Create a .env file in the "
                "project root with GROQ_API_KEY=your_key and try again."
            ),
        )

    try:
        result = tripmate_graph.invoke({
            "source": trip.source,
            "destination": trip.destination,
            "days": trip.days,
            "budget": trip.budget,
            "travelers": trip.travelers,
            "flight_details": "",
            "hotel_details": "",
            "itinerary": "",
            "expense_report": "",
        })
    except ValueError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=502,
            detail=f"Failed to generate travel plan: {exc}",
        ) from exc

    return {
        "message": "Trip planned successfully!",
        "flight_details": result["flight_details"],
        "hotel_details": result["hotel_details"],
        "itinerary": result["itinerary"],
        "expense_report": result["expense_report"],
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("backend.main:app", host="127.0.0.1", port=8000, reload=True)
