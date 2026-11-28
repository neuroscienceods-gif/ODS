from fastapi import APIRouter
from app.schemas import HealthResponse

router = APIRouter(tags=["Sistema"])

@router.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(status="online", service="NeuroPrevent AI")
