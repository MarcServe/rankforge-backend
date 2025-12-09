from pydantic import BaseModel

class KeywordDensity(BaseModel):
    keyword: str
    count: int
    density_percent: float

class ValidationReport(BaseModel):
    header_structure_ok: bool
    primary_keyword_in_title: bool
    primary_keyword_in_intro: bool
    keyword_densities: list[KeywordDensity]
    schema_valid: bool
    content_score: float
    notes: list[str]

