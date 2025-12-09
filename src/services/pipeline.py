from typing import Optional
from ..models.job import JobState
from ..agents.serp_agent import SERPAgent
from ..agents.outline_agent import OutlineAgent
from ..agents.writer_agent import WriterAgent
from ..agents.validator_agent import ValidatorAgent
from ..agents.linking_agent import LinkingAgent

class ArticlePipeline:
    def __init__(
        self,
        serp_agent: Optional[SERPAgent] = None,
        outline_agent: Optional[OutlineAgent] = None,
        writer_agent: Optional[WriterAgent] = None,
        validator_agent: Optional[ValidatorAgent] = None,
        linking_agent: Optional[LinkingAgent] = None,
    ):
        self.serp_agent = serp_agent or SERPAgent()
        self.outline_agent = outline_agent or OutlineAgent()
        self.writer_agent = writer_agent or WriterAgent()
        self.validator_agent = validator_agent or ValidatorAgent()
        self.linking_agent = linking_agent or LinkingAgent()

    async def run(self, job: JobState) -> JobState:
        # Step 1: SERP
        job.status = "running"
        serp_results, serp_analysis = await self.serp_agent.analyze(
            topic=job.input.topic,
            language=job.input.language,
        )
        job.serp_results = serp_results
        job.serp_analysis = serp_analysis

        # Step 2: Outline
        outline = self.outline_agent.generate_outline(serp_analysis)
        job.outline = outline

        # Step 3: Article
        article = await self.writer_agent.write_article(
            outline=outline,
            primary_keyword=serp_analysis.primary_keyword,
            word_count=job.input.word_count,
            language=job.input.language,
        )
        job.article = article

        # Step 4: Linking
        linking_plan = self.linking_agent.generate(job.input.topic)
        job.linking_plan = linking_plan

        # Step 5: Validation
        validation = self.validator_agent.validate(article)
        job.validation = validation

        job.status = "completed"
        return job

pipeline = ArticlePipeline()

