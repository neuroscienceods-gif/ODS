from pydantic import BaseModel, Field, ConfigDict
from typing import Literal

class DemoScreeningRequest(BaseModel):
    # Cinco respostas booleanas; true = sim, false = não.
    answers: list[bool] = Field(min_length=5, max_length=5)

class DemoScreeningResponse(BaseModel):
    assessment_type: str
    signal: Literal["baixo", "moderado", "alto"]
    affirmative_answers: int
    message: str
    next_steps: list[str]
    disclaimer: str

class HealthServiceOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    service_type: str
    address: str
    city: str
    state: str
    latitude: float
    longitude: float

class HealthResponse(BaseModel):
    status: str
    service: str
