from pydantic import BaseModel


class AnalyticsSummary(BaseModel):
    total_members: int
    total_events: int
    total_rsvps: int
    attended_events: int
    follow_ups_needed: int
    donation_total: float
    engagement_rate: float
