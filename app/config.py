import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()


def to_bool(value: Optional[str], default: bool = False) -> bool:
    if value is None:
        return default
    return value.strip().lower() in ("1", "true", "yes", "y", "on")


class Settings:
    PACO_USE_OPENAI: bool = to_bool(os.getenv("PACO_USE_OPENAI"), True)
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    OPENAI_MODEL: str = os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
    PACO_BACKEND_TOKEN: str = os.getenv("PACO_BACKEND_TOKEN", "")


settings = Settings()
