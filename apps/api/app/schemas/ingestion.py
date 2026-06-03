from pydantic import BaseModel


class RawIngestionRecord(BaseModel):
    source: str
    member_name: str | None = None
    email: str | None = None
    event_type: str | None = None
    skill_area: str | None = None
    outreach_interest: str | None = None
    attendance_status: str | None = None
    engagement_level: str | None = None
    follow_up_needed: bool = False
    ministry_business_category: str | None = None
    location_community_served: str | None = None
    donation_amount: float | None = None
    notes: str | None = None
