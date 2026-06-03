from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.analytics import router as analytics_router
from app.api.ingestion import router as ingestion_router
from app.api.rag import router as rag_router
from app.core.config import settings

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analytics_router, prefix="/api/analytics", tags=["Analytics"])
app.include_router(ingestion_router, prefix="/api/ingestion", tags=["Ingestion"])
app.include_router(rag_router, prefix="/api/rag", tags=["RAG"])


@app.get("/")
def root():
    return {
        "message": "Mission Labs Member Analytics API",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}
