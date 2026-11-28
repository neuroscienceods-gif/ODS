from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.database import Base, engine
from app import models
from app.routers import health, screenings, services

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Criação automática apenas para protótipo; produção deve usar Alembic.
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title=settings.app_name, version="0.1.0",
              description="API de protótipo do NeuroPrevent AI.", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware, allow_origins=settings.cors_origins,
    allow_credentials=False, allow_methods=["GET", "POST"],
    allow_headers=["Content-Type", "Authorization"]
)
app.include_router(health.router, prefix=settings.api_prefix)
app.include_router(screenings.router, prefix=settings.api_prefix)
app.include_router(services.router, prefix=settings.api_prefix)

@app.get("/")
def root():
    return {"project": "NeuroPrevent AI", "docs": "/docs", "api": settings.api_prefix}
