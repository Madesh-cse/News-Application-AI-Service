
from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    return {
        "success": True,
        "service": "daily-chronicle-ai",
        "status": "healthy",
        "message": "AI service is running",
    }
