from ..models.article import Article
from ..models.validation import ValidationReport, KeywordDensity
from ..utils.seo_rules import compute_keyword_density

class ValidatorAgent:
    def validate(self, article: Article) -> ValidationReport:
        body = article.body_markdown
        primary = article.keyword_analysis.primary_keyword
        
        header_structure_ok = "# " in body and "## " in body
        primary_in_title = primary.lower() in article.title.lower()
        primary_in_intro = primary.lower() in body[:300].lower()
        
        densities = []
        for kw in [primary] + article.keyword_analysis.secondary_keywords:
            kd = compute_keyword_density(body, kw)
            densities.append(
                KeywordDensity(keyword=kw, count=kd.count, density_percent=kd.density_percent)
            )

        schema_valid = "@context" in article.structured_data.json_ld

        notes = []
        if not primary_in_intro:
            notes.append("Primary keyword not found in intro.")
        if not header_structure_ok:
            notes.append("Header structure may be incorrect.")
            
        content_score = 0.8  # stubbed score

        return ValidationReport(
            header_structure_ok=header_structure_ok,
            primary_keyword_in_title=primary_in_title,
            primary_keyword_in_intro=primary_in_intro,
            keyword_densities=densities,
            schema_valid=schema_valid,
            content_score=content_score,
            notes=notes,
        )

