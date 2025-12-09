from typing import List
from pydantic import BaseModel

class OutlineSection(BaseModel):
    heading: str
    level: int  # 1 = H1, 2 = H2, 3 = H3
    slug: str
    children: list["OutlineSection"] = []

OutlineSection.model_rebuild()

class ArticleOutline(BaseModel):
    h1: str
    sections: list[OutlineSection]
    faqs: list[str] = []

