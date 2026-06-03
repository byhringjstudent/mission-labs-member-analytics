from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.ingestion import RawIngestionRecord
from app.services.transformer import transform_record
from app.services.loader import load_engagement_record

router = APIRouter()


@router.post("/record")
def ingest_record(record: RawIngestionRecord, db: Session = Depends(get_db)):
    normalized = transform_record(record)
    event = load_engagement_record(db, normalized)
    return {"status": "loaded", "engagement_event_id": event.id}
