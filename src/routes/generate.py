from fastapi import APIRouter, HTTPException
from ..models.job import JobInput, JobState
from ..services.job_manager import job_manager
from ..services.pipeline import pipeline

router = APIRouter(tags=["generation"])

@router.post("/generate", response_model=JobState)
async def create_generation_job(payload: JobInput):
    job = job_manager.create_job(payload)
    
    # For simplicity in this test, we run synchronously here.
    try:
        job = await pipeline.run(job)
        job_manager.update_job(job, job.status)
    except Exception as e:
        job.error_message = str(e)
        job_manager.update_job(job, "failed")
        raise HTTPException(status_code=500, detail=f"Generation failed: {str(e)}")
        
    return job

@router.get("/jobs/{job_id}", response_model=JobState)
async def get_job(job_id: str):
    job = job_manager.get_job(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job
