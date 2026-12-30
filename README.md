# C2C Recruitment Automation API

A Python FastAPI prototype designed to simplify key steps in a C2C (Corp-to-Corp) recruitment workflow.

## Project Overview

This project demonstrates how recruitment tasks can be organized through a REST API, including searching sample job listings, managing recruiter information, preventing duplicate recruiter records, and generating personalized email drafts.

## Features

- **Job Search:** Search sample job listings by keyword, location, posting age, and C2C employment type.
- **Recruiter Management:** Add and manage recruiter information.
- **Duplicate Prevention:** Prevent duplicate recruiter entries.
- **Email Draft Preview:** Generate personalized recruiter outreach drafts for review.
- **API Documentation:** Interactive API documentation through Swagger UI.

## Technology Stack

- Python
- FastAPI
- Uvicorn
- Pydantic
- Pandas

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome message |
| GET | `/health` | Health check |
| GET | `/jobs` | View sample jobs |
| POST | `/jobs/search` | Search job listings |
| GET | `/recruiters` | View recruiters |
| POST | `/recruiters` | Add a recruiter |
| POST | `/emails/preview` | Generate an email draft |

## Installation and Setup

1. Clone the repository:

   ```bash
   git clone https://github.com/Jashu067/c2c-recruitment-automation.git
   cd c2c-recruitment-automation
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows PowerShell:

   ```powershell
   .\venv\Scripts\Activate.ps1
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the API:

   ```bash
   python -m uvicorn main:app --reload
   ```

5. Open the interactive API documentation:

   http://127.0.0.1:8000/docs

## Testing Evidence

Screenshots demonstrating API testing are included in this repository:

- Successful C2C job search
- Recruiter creation
- Duplicate recruiter prevention
- Email draft preview

## Important Limitations

This is an educational prototype using fictional sample data.

- It does not connect to or scrape LinkedIn.
- It does not perform live job searches.
- It does not send emails.
- Email functionality generates drafts for review only.
- No real recruiter credentials or personal information are required.

## Future Improvements

- Database integration
- Advanced job filtering
- Recruiter dashboard
- Authentication and role-based access
- Secure, consent-based email integration

## Author

**Jashwanth**

GitHub: https://github.com/Jashu067
