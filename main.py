from contextlib import asynccontextmanager
import sqlite3
from typing import List

from fastapi import Depends, FastAPI, HTTPException, status

from database import get_db, init_db
from schemas import JobCreate, JobResponse, JobUpdate


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield


app = FastAPI(
    title="Jobs REST API",
    description="A beginner-friendly CRUD API for Job listings using FastAPI and SQLite.",
    version="1.0.0",
    lifespan=lifespan,
)


@app.get("/")
def root():
    return {"message": "Welcome to the Jobs API! Visit /docs for interactive documentation."}


@app.post("/jobs", response_model=JobResponse, status_code=status.HTTP_201_CREATED)
def create_job(job: JobCreate, db: sqlite3.Connection = Depends(get_db)):
    cursor = db.execute(
        """
        INSERT INTO jobs (title, company, location, salary, job_type, description)
        VALUES (?, ?, ?, ?, ?, ?)
        """,
        (job.title, job.company, job.location, job.salary, job.job_type, job.description),
    )
    db.commit()
    new_id = cursor.lastrowid
    row = db.execute("SELECT * FROM jobs WHERE id = ?", (new_id,)).fetchone()
    return dict(row)


@app.get("/jobs", response_model=List[JobResponse])
def list_jobs(db: sqlite3.Connection = Depends(get_db)):
    rows = db.execute("SELECT * FROM jobs ORDER BY id DESC").fetchall()
    return [dict(row) for row in rows]


@app.get("/jobs/{job_id}", response_model=JobResponse)
def get_job(job_id: int, db: sqlite3.Connection = Depends(get_db)):
    row = db.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if row is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Job with id {job_id} not found",
        )
    return dict(row)


@app.put("/jobs/{job_id}", response_model=JobResponse)
def update_job(job_id: int, job_update: JobUpdate, db: sqlite3.Connection = Depends(get_db)):
    existing = db.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if existing is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Job with id {job_id} not found",
        )

    updates = job_update.model_dump(exclude_unset=True)
    if not updates:
        return dict(existing)

    allowed_fields = {"title", "company", "location", "salary", "job_type", "description"}
    fields_to_update = {k: v for k, v in updates.items() if k in allowed_fields}
    if not fields_to_update:
        return dict(existing)

    set_clause = ", ".join(f"{field} = ?" for field in fields_to_update)
    values = list(fields_to_update.values()) + [job_id]

    db.execute(f"UPDATE jobs SET {set_clause} WHERE id = ?", values)
    db.commit()

    updated = db.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    return dict(updated)


@app.delete("/jobs/{job_id}")
def delete_job(job_id: int, db: sqlite3.Connection = Depends(get_db)):
    existing = db.execute("SELECT * FROM jobs WHERE id = ?", (job_id,)).fetchone()
    if existing is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Job with id {job_id} not found",
        )

    db.execute("DELETE FROM jobs WHERE id = ?", (job_id,))
    db.commit()
    return {"message": f"Job {job_id} deleted successfully"}
