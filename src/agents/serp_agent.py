from typing import List, Optional
from ..clients.serp_client import SERPClient
from ..models.serp import SERPResult, SERPAnalysis

class SERPAgent:
    def __init__(self, client: Optional[SERPClient] = None):
        self.client = client or SERPClient()

    async def analyze(self, topic: str, language: str = "en") -> tuple[list[SERPResult], SERPAnalysis]:
        results = await self.client.fetch_top_results(topic, language)
        
        # Very naive analysis just to show structure
        titles = [r.title.lower() for r in results]
        common_subtopics = []
        for keyword in ["tools", "software", "apps", "remote teams", "collaboration", "productivity"]:
            if any(keyword in t for t in titles):
                common_subtopics.append(keyword)

        analysis = SERPAnalysis(
            primary_keyword=topic,
            secondary_keywords=["remote work tools", "team productivity", "collaboration apps"],
            common_subtopics=common_subtopics,
            search_intent="Commercial investigation / list-based comparison",
            avg_word_count_estimate=2000,
        )
        return results, analysis

