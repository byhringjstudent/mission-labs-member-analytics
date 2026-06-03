from sqlalchemy.orm import Session

from app.models.member import Member
from app.models.engagement import EngagementEvent
from app.models.document_chunk import DocumentChunk
from app.schemas.ingestion import RawIngestionRecord


def get_or_create_member(db: Session, record: RawIngestionRecord) -> Member | None:
    if not record.email and not record.member_name:
        return None

    member = None
    if record.email:
        member = db.query(Member).filter(Member.email == record.email).first()

    if not member:
        member = Member(
            full_name=record.member_name or "Unknown Member",
            email=record.email,
            skill_area=record.skill_area,
            outreach_interest=record.outreach_interest,
            ministry_business_category=record.ministry_business_category,
            location_community_served=record.location_community_served,
        )
        db.add(member)
        db.flush()

    return member


def load_engagement_record(db: Session, record: RawIngestionRecord) -> EngagementEvent:
    member = get_or_create_member(db, record)

    event = EngagementEvent(
        member_id=member.id if member else None,
        source=record.source,
        event_type=record.event_type,
        attendance_status=record.attendance_status,
        engagement_level=record.engagement_level,
        follow_up_needed=record.follow_up_needed,
        donation_amount=record.donation_amount,
        notes=record.notes,
    )
    db.add(event)

    if record.notes:
        chunk = DocumentChunk(
            source=record.source,
            title=f"{record.source} note for {record.member_name or 'unknown'}",
            content=record.notes,
            embedding=None,
        )
        db.add(chunk)

    db.commit()
    db.refresh(event)
    return event
