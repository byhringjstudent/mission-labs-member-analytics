from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.document_chunk import DocumentChunk

router = APIRouter()


@router.get("/search")
def semantic_search(q: str, db: Session = Depends(get_db)):
    # Starter implementation: keyword fallback.
    # Next step: generate embeddings and query pgvector by cosine distance.
    rows = (
        db.query(DocumentChunk)
        .filter(DocumentChunk.content.ilike(f"%{q}%"))
        .limit(10)
        .all()
    )

    return [
        {
            "id": row.id,
            "source": row.source,
            "title": row.title,
            "content": row.content,
        }
        for row in rows
    ]
