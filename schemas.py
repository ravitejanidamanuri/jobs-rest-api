from typing import Optional
from pydantic import BaseModel, Field


class JobBase(BaseModel):
    title: str = Field(..., examples=["Junior Python Developer"])
    company: str = Field(..., examples=["Acme Tech"])
    location: str = Field(..., examples=["Remote"])
    salary: Optional[int] = Field(None, examples=[70000])
    job_type: str = Field(..., examples=["Full-time"])
    description: str = Field(..., examples=["Build and maintain REST APIs using FastAPI."])


class JobCreate(JobBase):
    pass


class JobUpdate(BaseModel):
    title: Optional[str] = None
    company: Optional[str] = None
    location: Optional[str] = None
    salary: Optional[int] = None
    job_type: Optional[str] = None
    description: Optional[str] = None


class JobResponse(JobBase):
    id: int
