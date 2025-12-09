from datetime import datetime
from typing import Any, Optional
from pydantic import BaseModel
from .common import JobStatus
from .article import Article
from .serp import SERPAnalysis, SERPResult
from .outline import ArticleOutline
from .linking import LinkingPlan
from .validation import ValidationReport

class JobInput(BaseModel):
    topic: str
    word_count: int = 1500
    language: str = "en"

class JobState(BaseModel):
    id: str
    status: JobStatus
    created_at: datetime
    updated_at: datetime
    input: JobInput
    serp_results: Optional[list[SERPResult]] = None
    serp_analysis: Optional[SERPAnalysis] = None
    outline: Optional[ArticleOutline] = None
    article: Optional[Article] = None
    linking_plan: Optional[LinkingPlan] = None
    validation: Optional[ValidationReport] = None
    error_message: Optional[str] = None

