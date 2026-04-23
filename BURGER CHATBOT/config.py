import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    LLM_MODEL: str      = os.getenv("LLM_MODEL", "gpt-4o-mini")
    BASE_API_URL: str   = os.getenv("BASE_API_URL", "https://api.example.com")
    API_TIMEOUT: int    = int(os.getenv("API_TIMEOUT", "10"))
    APP_HOST: str       = os.getenv("APP_HOST", "0.0.0.0")
    APP_PORT: int       = int(os.getenv("APP_PORT", "8000"))
    LOG_LEVEL: str      = os.getenv("LOG_LEVEL", "INFO")

config = Config()
