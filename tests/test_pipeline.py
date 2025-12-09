import pytest
from src.models.job import JobInput
from src.services.pipeline import pipeline
from src.services.job_manager import job_manager

@pytest.mark.asyncio
async def test_pipeline_end_to_end():
    job_input = JobInput(topic="best productivity tools for remote teams", word_count=1200, language="en")
    job = job_manager.create_job(job_input)
    
    job = await pipeline.run(job)
    
    assert job.status == "completed"
    assert job.article is not None
    assert "best productivity" in job.article.title.lower()
    assert job.validation is not None
    assert job.validation.header_structure_ok is True

