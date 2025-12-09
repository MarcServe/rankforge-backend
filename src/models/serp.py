from typing import List, Optional
from pydantic import BaseModel, HttpUrl

class SERPResult(BaseModel):
    rank: int
    url: HttpUrl
    title: str
    snippet: str

class SERPAnalysis(BaseModel):
    primary_keyword: str
    secondary_keywords: list[str]
    common_subtopics: list[str]
    search_intent: str
    avg_word_count_estimate: Optional[int] = None

