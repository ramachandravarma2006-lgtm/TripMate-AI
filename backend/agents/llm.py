import os
from pathlib import Path

from dotenv import load_dotenv
from langchain_groq import ChatGroq

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def load_env() -> None:
    """Load environment variables from .env (or .venv/.env) if present."""
    for env_path in (PROJECT_ROOT / ".env", PROJECT_ROOT / ".venv" / ".env"):
        if env_path.is_file():
            load_dotenv(dotenv_path=env_path)
            break


load_env()


def get_api_key() -> str | None:
    load_env()
    key = os.getenv("GROQ_API_KEY")
    if key:
        key = key.strip()
    return key or None


def get_llm(temperature: float = 0.3) -> ChatGroq:
    api_key = get_api_key()
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is not set. Add it to a .env file in the project root "
            "or set it as an environment variable."
        )
    return ChatGroq(
        model="openai/gpt-oss-20b",
        temperature=temperature,
        api_key=api_key,
    )
