from pydantic import BaseModel, HttpUrl

class InternalLinkSuggestion(BaseModel):
    anchor_text: str
    suggested_target_slug: str  # e.g. "seo-keyword-research-tools"

class ExternalReference(BaseModel):
    anchor_text: str
    url: HttpUrl
    context_hint: str  # where to place in article

class LinkingPlan(BaseModel):
    internal_links: list[InternalLinkSuggestion]
    external_references: list[ExternalReference]

