
from fastapi import FastAPI

from app.core.config import settings
from app.api.routes.health import router as health_router
from app.api.routes.ai import router as ai_router
from app.api.routes.research import router as research_router
from app.api.routes.topic_match import router as topic_match_router


app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="AI-powered news intelligence service for The Daily Chronicle",
)


app.include_router(health_router, prefix="/api/v1", tags=["Health"])
app.include_router(ai_router,prefix="/api/v1/ai",tags=["AI Integration"],)
app.include_router(research_router,prefix="/api/v1",tags=["AI Research Assistant"],)
app.include_router(topic_match_router,prefix="/api/v1/ai",tags=["AI Topic Matching"],)

@app.get("/")
async def root():
    return {
        "success": True,
        "message": "Welcome to Daily Chronicle AI Service",
        "version": settings.APP_VERSION,
    }
