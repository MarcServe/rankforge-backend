from datetime import datetime
from typing import Dict, Optional
import uuid
from ..models.job import JobInput, JobState
from ..models.common import JobStatus

class InMemoryJobManager:
    def __init__(self):
        self._jobs: Dict[str, JobState] = {}

    def create_job(self, job_input: JobInput) -> JobState:
        job_id = str(uuid.uuid4())
        now = datetime.utcnow()
        job = JobState(
            id=job_id,
            status="pending",
            created_at=now,
            updated_at=now,
            input=job_input,
        )
        self._jobs[job_id] = job
        return job

    def get_job(self, job_id: str) -> Optional[JobState]:
        return self._jobs.get(job_id)

    def update_job(self, job: JobState, status: JobStatus) -> JobState:
        job.status = status
        job.updated_at = datetime.utcnow()
        self._jobs[job.id] = job
        return job

job_manager = InMemoryJobManager()

