import os
from pathlib import Path
from dotenv import load_dotenv

project_root = Path(__file__).resolve().parent.parent
env_paths = (
    project_root / ".env",
    project_root / ".venv" / ".env",
)

for env_path in env_paths:
    if env_path.is_file():
        load_dotenv(dotenv_path=env_path)
        break

key = os.getenv("GROQ_API_KEY")

if key:
    print("Groq API key loaded successfully!")
    print("API key is configured.")
else:
    print("API key not found!")
    print("Check your .env file location and contents.")