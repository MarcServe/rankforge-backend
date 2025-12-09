from typing import List
from pydantic import BaseModel

class SEOMetadata(BaseModel):
    meta_title: str
    meta_description: str

class KeywordAnalysis(BaseModel):
    primary_keyword: str
    secondary_keywords: list[str]
    semantic_keywords: list[str]

class StructuredData(BaseModel):
    """Minimal JSON-LD representation."""
    json_ld: dict

class Article(BaseModel):
    title: str
    language: str
    word_count_target: int
    body_markdown: str
    seo: SEOMetadata
    keyword_analysis: KeywordAnalysis
    structured_data: StructuredData

