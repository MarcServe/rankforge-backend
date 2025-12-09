from ..models.outline import ArticleOutline, OutlineSection
from ..models.serp import SERPAnalysis
import re

class OutlineAgent:
    def generate_outline(self, analysis: SERPAnalysis) -> ArticleOutline:
        def slugify(text: str) -> str:
            return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")

        h1 = f"Best {analysis.primary_keyword.capitalize()} in {analysis.avg_word_count_estimate or ''}".strip()
        
        sections: list[OutlineSection] = []

        intro = OutlineSection(
            heading="Introduction",
            level=2,
            slug=slugify("Introduction"),
            children=[],
        )
        sections.append(intro)

        benefits = OutlineSection(
            heading="Why Productivity Tools Matter for Remote Teams",
            level=2,
            slug=slugify("Why Productivity Tools Matter for Remote Teams"),
            children=[],
        )

        categories = OutlineSection(
            heading="Key Categories of Productivity Tools",
            level=2,
            slug=slugify("Key Categories of Productivity Tools"),
            children=[
                OutlineSection(
                    heading="Communication & Meetings",
                    level=3,
                    slug=slugify("Communication & Meetings"),
                    children=[],
                ),
                OutlineSection(
                    heading="Project & Task Management",
                    level=3,
                    slug=slugify("Project & Task Management"),
                    children=[],
                ),
                OutlineSection(
                    heading="Documentation & Knowledge Sharing",
                    level=3,
                    slug=slugify("Documentation & Knowledge Sharing"),
                    children=[],
                ),
            ],
        )

        comparison = OutlineSection(
            heading="How to Choose the Right Tools for Your Team",
            level=2,
            slug=slugify("How to Choose the Right Tools for Your Team"),
            children=[],
        )

        conclusion = OutlineSection(
            heading="Conclusion & Next Steps",
            level=2,
            slug=slugify("Conclusion & Next Steps"),
            children=[],
        )

        sections.extend([benefits, categories, comparison, conclusion])

        faqs = [
            "What are the best productivity tools for remote teams?",
            "How many tools should a remote team use?",
            "How do I get my team to adopt new tools?"
        ]

        return ArticleOutline(h1=h1, sections=sections, faqs=faqs)

