import sys
from pathlib import Path

reconfigure = getattr(sys.stdout, "reconfigure", None)
if callable(reconfigure):
    reconfigure(encoding="utf-8", errors="replace")

project_root = Path(__file__).resolve().parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

from backend.coordinator import coordinator

result = coordinator(
    source="Hyderabad",
    destination="Goa",
    days=4,
    budget=20000,
    travelers=2
)

for agent, response in result.items():
    print("\n" + "=" * 50)
    print(agent.upper())
    print("=" * 50)
    print(response)