from fastapi import FastAPI
from app.routers import health, minutes

app = FastAPI(title="회의록 프로젝트", description="회의록 정리", version="0.0.0")

app.include_router(health.router)
app.include_router(minutes.router,prefix="/minutes", tags=["minutes"])


