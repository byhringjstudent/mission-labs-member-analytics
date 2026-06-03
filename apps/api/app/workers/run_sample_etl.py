import csv
from pathlib import Path

from app.db.session import SessionLocal
from app.schemas.ingestion import RawIngestionRecord
from app.services.transformer import transform_record
from app.services.loader import load_engagement_record


def run():
    csv_path = Path(__file__).resolve().parents[4] / "data" / "sample" / "sample_engagement.csv"
    db = SessionLocal()

    try:
        with csv_path.open("r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                raw = RawIngestionRecord(
                    source=row.get("source", "csv"),
                    member_name=row.get("member_name"),
                    email=row.get("email"),
                    event_type=row.get("event_type"),
                    skill_area=row.get("skill_area"),
                    outreach_interest=row.get("outreach_interest"),
                    attendance_status=row.get("attendance_status"),
                    follow_up_needed=row.get("follow_up_needed", "").lower() == "true",
                    ministry_business_category=row.get("ministry_business_category"),
                    location_community_served=row.get("location_community_served"),
                    donation_amount=float(row["donation_amount"]) if row.get("donation_amount") else None,
                    notes=row.get("notes"),
                )
                normalized = transform_record(raw)
                load_engagement_record(db, normalized)
        print("Sample ETL completed successfully.")
    finally:
        db.close()


if __name__ == "__main__":
    run()
