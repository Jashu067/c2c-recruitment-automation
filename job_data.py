from datetime import datetime, timedelta, timezone

now = datetime.now(timezone.utc)

def stamp(hours_ago):
    return (now - timedelta(hours=hours_ago)).isoformat().replace("+00:00", "Z")

# Fictional records for local testing only. The email addresses use example.com.
SAMPLE_JOBS = [
    {
        "id": 1,
        "title": "Java Developer – C2C",
        "company": "ABC Technologies",
        "location": "Dallas, TX",
        "country": "US",
        "employment_type": "C2C Contract",
        "posted_at": stamp(3),
        "recruiter_name": "Jordan Lee",
        "recruiter_email": "jordan.lee@example.com",
        "post_url": "https://example.com/jobs/1",
        "description": "Hiring Java Developer with Java, Spring Boot and REST API experience. C2C candidates welcome."
    },
    {
        "id": 2,
        "title": "Senior Java Engineer",
        "company": "Northstar Systems",
        "location": "Austin, TX",
        "country": "US",
        "employment_type": "C2C Contract",
        "posted_at": stamp(12),
        "recruiter_name": "Taylor Morgan",
        "recruiter_email": "taylor.morgan@example.com",
        "post_url": "https://example.com/jobs/2",
        "description": "Seeking Java Developer with microservices and Spring Boot skills. C2C only."
    },
    {
        "id": 3,
        "title": "Java Developer – Full Time",
        "company": "BrightPath",
        "location": "New York, NY",
        "country": "US",
        "employment_type": "Full-Time",
        "posted_at": stamp(5),
        "recruiter_name": "Casey Patel",
        "recruiter_email": "casey.patel@example.com",
        "post_url": "https://example.com/jobs/3",
        "description": "Full-time Java Developer role. C2C not available."
    },
    {
        "id": 4,
        "title": "Java Developer – C2C",
        "company": "Maple Digital",
        "location": "Toronto, Canada",
        "country": "CA",
        "employment_type": "C2C Contract",
        "posted_at": stamp(2),
        "recruiter_name": "Alex Kim",
        "recruiter_email": "alex.kim@example.com",
        "post_url": "https://example.com/jobs/4",
        "description": "Java Developer with Spring Boot. C2C contract."
    },
    {
        "id": 5,
        "title": "Java Developer – C2C",
        "company": "OldTown Consulting",
        "location": "Chicago, IL",
        "country": "US",
        "employment_type": "C2C Contract",
        "posted_at": stamp(40),
        "recruiter_name": "Riley Chen",
        "recruiter_email": "riley.chen@example.com",
        "post_url": "https://example.com/jobs/5",
        "description": "Java Developer with REST APIs. C2C contract."
    },
    {
        "id": 6,
        "title": "QA Automation Engineer",
        "company": "QualityWorks",
        "location": "Seattle, WA",
        "country": "US",
        "employment_type": "C2C Contract",
        "posted_at": stamp(4),
        "recruiter_name": "Sam Rivera",
        "recruiter_email": "sam.rivera@example.com",
        "post_url": "https://example.com/jobs/6",
        "description": "QA automation and Selenium role. C2C contract."
    }
]
