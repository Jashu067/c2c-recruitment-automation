from datetime import datetime, timedelta, timezone
from typing import Optional
from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, Field
from database import load_recruiters, save_recruiter, recruiter_exists
from job_data import SAMPLE_JOBS

app = FastAPI(
    title="C2C Recruitment Automation API",
    description="A beginner-friendly prototype using sample job-post data. No LinkedIn scraping or email sending.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SearchRequest(BaseModel):
    keyword: str = Field(default="Java Developer", min_length=2)
    location: str = "US"
    hours: int = Field(default=24, ge=1, le=720)
    c2c_only: bool = True

class RecruiterCreate(BaseModel):
    name: str
    email: EmailStr
    company: str = ""
    role: str = "Java Developer"
    post_url: str = ""
    notes: str = ""

class EmailPreviewRequest(BaseModel):
    recruiter_name: str
    recruiter_email: EmailStr
    candidate_name: str = "Your Name"
    role: str = "Java Developer"
    skills: str = "Java, Spring Boot, REST APIs"
    availability: str = "immediately"
    company: str = ""

@app.get("/")
def home():
    return {
        "message": "C2C Recruitment Automation API is running",
        "docs": "/docs",
        "note": "This demo uses sample data only."
    }

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/jobs")
def get_jobs():
    return {"count": len(SAMPLE_JOBS), "jobs": SAMPLE_JOBS}

@app.post("/jobs/search")
def search_jobs(request: SearchRequest):
    cutoff = datetime.now(timezone.utc) - timedelta(hours=request.hours)
    keyword = request.keyword.casefold()
    location = request.location.casefold()
    matches = []

    for job in SAMPLE_JOBS:
        posted = datetime.fromisoformat(job["posted_at"].replace("Z", "+00:00"))
        text = " ".join([job["title"], job["description"], job["employment_type"]]).casefold()
        is_recent = posted >= cutoff
        keyword_match = keyword in text or all(part in text for part in keyword.split())
        us_match = job["country"].casefold() in ("us", "usa", "united states")
        location_match = location in ("us", "usa", "united states") and us_match or location in job["location"].casefold()
        c2c_match = (
    not request.c2c_only
    or "c2c" in job["employment_type"].casefold()
)
        if is_recent and keyword_match and location_match and c2c_match:
            matches.append(job)

    return {
        "query": request.model_dump(),
        "count": len(matches),
        "jobs": matches,
        "data_note": "Results are illustrative sample records, not live LinkedIn posts."
    }

@app.get("/recruiters")
def get_recruiters():
    records = load_recruiters()
    return {"count": len(records), "recruiters": records}

@app.post("/recruiters", status_code=201)
def add_recruiter(recruiter: RecruiterCreate):
    data = recruiter.model_dump()
    if recruiter_exists(data["email"]):
        raise HTTPException(status_code=409, detail="A recruiter with this email already exists.")
    save_recruiter(data)
    return {"message": "Recruiter saved", "recruiter": data}

@app.post("/emails/preview")
def preview_email(request: EmailPreviewRequest):
    subject = f"{request.role} – C2C opportunity"
    company_line = f" at {request.company}" if request.company else ""
    body = f"""Hi {request.recruiter_name},

I saw your post regarding the {request.role} opportunity{company_line}. I am reaching out to express interest.

My experience includes {request.skills}. I am available {request.availability} and would be happy to share my resume or discuss the requirement.

Thank you for your time.

Best regards,
{request.candidate_name}
"""
    return {
        "to": str(request.recruiter_email),
        "subject": subject,
        "body": body,
        "sending_enabled": False,
        "note": "Preview only. Review consent, accuracy, and applicable email rules before sending."
    }
