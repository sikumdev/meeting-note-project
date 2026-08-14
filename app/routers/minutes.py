from fastapi import APIRouter

from app.schemas.minutes import MinutesRequest
router = APIRouter()


@router.post("/analyze")
async def meeting_analyze(notes: MinutesRequest,):
    """
    
    """
    return {"status":"ok", "service":"meeting"}

@router.post("/notify")
async def meeting_notify():
    """
    
    """
    return {"status":"ok", "service":"meeting"}