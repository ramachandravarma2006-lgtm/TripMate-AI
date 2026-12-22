import sys
from pathlib import Path

project_root = Path(__file__).resolve().parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from backend.graph import tripmate_graph

result = tripmate_graph.invoke({
    "source": "Hyderabad",
    "destination": "Goa",
    "days": 4,
    "budget": 20000,
    "travelers": 2,
    "flight_details": "",
    "hotel_details": "",
    "itinerary": "",
    "expense_report": ""
})

for key, value in result.items():
    print("\n" + "=" * 50)
    print(key.upper())
    print("=" * 50)
    print(value)