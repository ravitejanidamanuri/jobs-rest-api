# Jobs REST API

A CRUD API for job listings, built with Python, FastAPI and SQLite.

## Endpoints
- GET /jobs : list all jobs
- POST /jobs : create a job
- GET /jobs/{job_id} : get one job
- PUT /jobs/{job_id} : update a job
- DELETE /jobs/{job_id} : delete a job

## Run

```
pip install -r requirements.txt
uvicorn main:app --reload
```
Open http://127.0.0.1:8000/docs
