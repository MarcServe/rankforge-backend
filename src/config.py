from typing import Optional
from pydantic import BaseModel
import os
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseModel):
    app_name: str = "SEO Article Generator"
    serp_use_mock: bool = True
    openai_api_key: Optional[str] = None
    serpapi_api_key: Optional[str] = None

    @classmethod
    def from_env(cls) -> "Settings":
        return cls(
            serp_use_mock=os.getenv("SERP_USE_MOCK", "true").lower() == "true",
            openai_api_key=os.getenv("OPENAI_API_KEY"),
            serpapi_api_key=os.getenv("SERPAPI_API_KEY"),
        )

settings = Settings.from_env()
