from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import asyncio

from app.database.database import engine
from app.models import models
from app.routers import anomalies


async def create_tables():
    """Create database tables asynchronously"""
    async with engine.begin() as conn:
        await conn.run_sync(models.Base.metadata.create_all)


app = FastAPI(
    title="ODME - Department for Oversight of Mythological Entities",
    description="Mythological anomaly monitoring system",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(anomalies.router)


@app.on_event("startup")
async def startup_event():
    """Create database tables on startup"""
    await create_tables()


@app.get("/")
async def root():
    return {
        "message": "ODME API - Mythological Anomaly Monitoring System",
        "version": "1.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
