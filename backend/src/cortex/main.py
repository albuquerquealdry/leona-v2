"""Main FastAPI application for Cortex."""

import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse
from pydantic_settings import BaseSettings
import structlog

from cortex.infrastructure.persistence.database import Database
from cortex.modules.user_intelligence.api.routes.users import router as users_router
from cortex.modules.user_intelligence.api.routes.sprint2 import router as sprint2_router


class Settings(BaseSettings):
    """Application settings."""

    database_url: str = "postgresql+asyncpg://cortex:cortex@localhost:5432/cortex"
    sync_database_url: str = "postgresql+psycopg2://cortex:cortex@localhost:5432/cortex"

    class Config:
        env_file = ".env"
        extra = "allow"


settings = Settings()

logger = structlog.get_logger(__name__)

db = Database(settings.database_url)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager."""
    logger.info("Starting Cortex API")
    yield
    logger.info("Shutting down Cortex API")


app = FastAPI(
    title="Cortex API",
    description="Personal Operating System based on AI",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return JSONResponse(
        status_code=200,
        content={"status": "healthy"},
    )


app.include_router(users_router)
app.include_router(sprint2_router)