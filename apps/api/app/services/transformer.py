from app.schemas.ingestion import RawIngestionRecord


def normalize_text(value: str | None) -> str | None:
    if not value:
        return None
    return " ".join(value.strip().split())


def infer_engagement_level(record: RawIngestionRecord) -> str:
    if record.donation_amount and record.donation_amount > 0:
        return "high"
    if record.attendance_status and record.attendance_status.lower() == "attended":
        return "high"
    if record.attendance_status and record.attendance_status.lower() == "rsvp":
        return "medium"
    if record.follow_up_needed:
        return "medium"
    return record.engagement_level or "low"


def transform_record(record: RawIngestionRecord) -> RawIngestionRecord:
    record.member_name = normalize_text(record.member_name)
    record.email = normalize_text(record.email.lower() if record.email else None)
    record.event_type = normalize_text(record.event_type)
    record.skill_area = normalize_text(record.skill_area)
    record.outreach_interest = normalize_text(record.outreach_interest)
    record.attendance_status = normalize_text(record.attendance_status)
    record.ministry_business_category = normalize_text(record.ministry_business_category)
    record.location_community_served = normalize_text(record.location_community_served)
    record.engagement_level = infer_engagement_level(record)
    return record
