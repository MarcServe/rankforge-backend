from pydantic import BaseModel

class DensityResult(BaseModel):
    keyword: str
    count: int
    density_percent: float

def compute_keyword_density(text: str, keyword: str) -> DensityResult:
    words = text.lower().split()
    kw = keyword.lower()
    count = sum(1 for w in words if kw in w)
    total = max(len(words), 1)
    density = (count / total) * 100
    return DensityResult(keyword=keyword, count=count, density_percent=density)

