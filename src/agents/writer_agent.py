from typing import Optional
from ..clients.llm_client import LLMClient
from ..models.outline import ArticleOutline, OutlineSection
from ..models.article import Article, SEOMetadata, KeywordAnalysis, StructuredData

class WriterAgent:
    def __init__(self, llm: Optional[LLMClient] = None):
        self.llm = llm or LLMClient()

    async def _render_section(self, section: OutlineSection, primary_keyword: str) -> str:
        # In a real system, you'd create a nicely crafted prompt.
        prompt = (
            f"Write a section titled '{section.heading}' for an article about '{primary_keyword}'. "
            f"Use natural tone and include practical examples. Output in markdown without repeating the title."
        )
        content = await self.llm.generate(prompt)
        
        md = f"\n\n{'#' * section.level} {section.heading}\n\n{content}\n"
        for child in section.children:
            md += await self._render_section(child, primary_keyword)
        return md

    async def write_article(
        self,
        outline: ArticleOutline,
        primary_keyword: str,
        word_count: int,
        language: str,
    ) -> Article:
        body = f"# {outline.h1}\n\n"
        
        intro_prompt = (
            f"Write an engaging introduction for an article about '{primary_keyword}'. "
            f"Make it clear this is for remote teams. Target ~200 words."
        )
        intro = await self.llm.generate(intro_prompt)
        body += intro

        for section in outline.sections:
            body += await self._render_section(section, primary_keyword)

        faq_prompt = (
            f"Write a short FAQ section for an article about '{primary_keyword}'. "
            f"Use 3-5 concise Q&A pairs in markdown."
        )
        faq_content = await self.llm.generate(faq_prompt)
        body += "\n\n## FAQs\n\n" + faq_content

        meta_title = f"Best {primary_keyword.capitalize()} for Remote Teams"
        meta_description = (
            f"Discover the best {primary_keyword} for remote teams, with practical recommendations, "
            f"tool categories, and tips for improving collaboration."
        )
        
        seo = SEOMetadata(meta_title=meta_title[:60], meta_description=meta_description[:160])
        
        keywords = KeywordAnalysis(
            primary_keyword=primary_keyword,
            secondary_keywords=["remote team tools", "productivity software", "collaboration apps"],
            semantic_keywords=["async communication", "knowledge sharing", "time tracking"],
        )
        
        structured_data = StructuredData(
            json_ld={
                "@context": "https://schema.org",
                "@type": "Article",
                "headline": meta_title,
                "inLanguage": language,
                "about": primary_keyword,
            }
        )

        return Article(
            title=outline.h1,
            language=language,
            word_count_target=word_count,
            body_markdown=body,
            seo=seo,
            keyword_analysis=keywords,
            structured_data=structured_data,
        )

