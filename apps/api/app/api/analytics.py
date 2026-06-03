from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.analytics import AnalyticsSummary
from app.services.analytics import get_summary

router = APIRouter()


@router.get("/summary", response_model=AnalyticsSummary)
def analytics_summary(db: Session = Depends(get_db)):
    return get_summary(db)


@router.get("/follow-ups")
def follow_ups(db: Session = Depends(get_db)):
    from app.models.engagement import EngagementEvent

    rows = db.query(EngagementEvent).filter(EngagementEvent.follow_up_needed == True).all()
    return [
        {
            "id": row.id,
            "source": row.source,
            "event_type": row.event_type,
            "engagement_level": row.engagement_level,
            "notes": row.notes,
        }
        for row in rows
    ]
