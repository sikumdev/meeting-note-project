from fastapi import APIRouter
router = APIRouter()

@router.get("/health", tags=["Health"])
async def health_check():
    """
    서버 상태 테스트용 엔드포인트
    """
    return {"status":"ok", "service":"meeting"}