import os
import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Ensure project root is on sys.path when run directly (e.g. `python backend/main.py`)
if __package__ is None or __package__ == "":
    if str(PROJECT_ROOT) not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT))

from backend.agents.llm import get_api_key
from backend.graph import tripmate_graph

app = FastAPI(title="TripMate AI")

# Allow frontend to communicate with backend when served from another origin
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
def serve_frontend():
    return FileResponse(PROJECT_ROOT / "index.html")


@app.get("/style.css")
def serve_css():
    return FileResponse(PROJECT_ROOT / "style.css", media_type="text/css")


@app.get("/script.js")
def serve_js():
    return FileResponse(PROJECT_ROOT / "script.js", media_type="application/javascript")


@app.get("/health")
def health():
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
                "GROQ_API_KEY is not configured. Set GROQ_API_KEY in your "
                "environment variables (or .env file) and try again."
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

    port = int(os.getenv("PORT", "8000"))
    host = "0.0.0.0" if os.getenv("PORT") else "127.0.0.1"
    uvicorn.run("backend.main:app", host=host, port=port, reload=not os.getenv("PORT"))
