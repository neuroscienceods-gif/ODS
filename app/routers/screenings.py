from fastapi import APIRouter
from app.schemas import DemoScreeningRequest, DemoScreeningResponse
from app.services.screening import evaluate_demo_answers

router = APIRouter(prefix="/screenings", tags=["Autoavaliação"])

@router.post("/demo", response_model=DemoScreeningResponse)
def create_demo_screening(payload: DemoScreeningRequest):
    # Processa em memória: as respostas não são armazenadas.
    return evaluate_demo_answers(payload)
