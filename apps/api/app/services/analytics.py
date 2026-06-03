from sqlalchemy.orm import Session

from app.models.member import Member
from app.models.engagement import EngagementEvent


def get_summary(db: Session) -> dict:
    total_members = db.query(Member).count()
    total_events = db.query(EngagementEvent).count()
    total_rsvps = db.query(EngagementEvent).filter(EngagementEvent.attendance_status.ilike("%rsvp%")).count()
    attended_events = db.query(EngagementEvent).filter(EngagementEvent.attendance_status.ilike("%attended%")).count()
    follow_ups_needed = db.query(EngagementEvent).filter(EngagementEvent.follow_up_needed == True).count()

    donation_rows = db.query(EngagementEvent).filter(EngagementEvent.donation_amount.isnot(None)).all()
    donation_total = float(sum(float(row.donation_amount or 0) for row in donation_rows))

    engagement_rate = round((attended_events / total_events) * 100, 2) if total_events else 0.0

    return {
        "total_members": total_members,
        "total_events": total_events,
        "total_rsvps": total_rsvps,
        "attended_events": attended_events,
        "follow_ups_needed": follow_ups_needed,
        "donation_total": donation_total,
        "engagement_rate": engagement_rate,
    }
