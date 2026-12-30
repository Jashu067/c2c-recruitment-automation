import csv
from pathlib import Path

CSV_PATH = Path(__file__).parent / "recruiter_data.csv"
FIELDS = ["name", "email", "company", "role", "post_url", "notes"]

def load_recruiters():
    if not CSV_PATH.exists():
        return []
    with CSV_PATH.open("r", newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def recruiter_exists(email: str) -> bool:
    return any(r.get("email", "").casefold() == email.casefold() for r in load_recruiters())

def save_recruiter(data: dict):
    file_exists = CSV_PATH.exists()
    with CSV_PATH.open("a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS)
        if not file_exists or CSV_PATH.stat().st_size == 0:
            writer.writeheader()
        writer.writerow({key: data.get(key, "") for key in FIELDS})
