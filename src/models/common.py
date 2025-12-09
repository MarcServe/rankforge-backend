from pydantic import BaseModel, Field
from datetime import datetime
from typing import Literal

class BaseSchema(BaseModel):
    class Config:
        extra = "forbid"

JobStatus = Literal["pending", "running", "completed", "failed"]

