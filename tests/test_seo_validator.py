from src.models.article import Article, SEOMetadata, KeywordAnalysis, StructuredData
from src.agents.validator_agent import ValidatorAgent

def test_validator_checks_keyword_in_title():
    article = Article(
        title="Best productivity tools for remote teams",
        language="en",
        word_count_target=1500,
        body_markdown="# Best productivity tools for remote teams\n\nIntro with productivity tools...\n",
        seo=SEOMetadata(meta_title="Best productivity tools", meta_description="Desc"),
        keyword_analysis=KeywordAnalysis(
            primary_keyword="productivity tools",
            secondary_keywords=[],
            semantic_keywords=[],
        ),
        structured_data=StructuredData(json_ld={"@context": "https://schema.org", "@type": "Article"}),
    )

    validator = ValidatorAgent()
    report = validator.validate(article)
    
    assert report.primary_keyword_in_title is True
    assert report.schema_valid is True

