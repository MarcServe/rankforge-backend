from pathlib import Path
from typing import List, Optional
import json
import httpx
from ..models.serp import SERPResult
from ..config import settings

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

class SERPClient:
    """Abstraction over real or mock SERP provider."""

    async def fetch_top_results(self, query: str, language: str = "en", limit: int = 10) -> list[SERPResult]:
        if settings.serp_use_mock:
            return self._load_mock("mock_serp_best_productivity_tools.json")
        
        # Real integration with SerpAPI
        if not settings.serpapi_api_key:
            print("Warning: No SERPAPI_API_KEY found, falling back to mock.")
            return self._load_mock("mock_serp_best_productivity_tools.json")

        try:
            async with httpx.AsyncClient() as client:
                response = await client.get(
                    "https://serpapi.com/search",
                    params={
                        "api_key": settings.serpapi_api_key,
                        "q": query,
                        "hl": language,
                        "google_domain": "google.com",
                        "num": limit
                    },
                    timeout=30.0
                )
                response.raise_for_status()
                data = response.json()
                
                results = []
                # Extract organic results
                organic_results = data.get("organic_results", [])
                for item in organic_results:
                    results.append(SERPResult(
                        rank=item.get("position", 0),
                        url=item.get("link", ""),
                        title=item.get("title", ""),
                        snippet=item.get("snippet", "")
                    ))
                return results
        except Exception as e:
            print(f"Error fetching SERP results: {e}")
            return self._load_mock("mock_serp_best_productivity_tools.json")

    def _load_mock(self, filename: str) -> list[SERPResult]:
        path = DATA_DIR / filename
        data = json.load(path.open())
        return [SERPResult(**item) for item in data]
