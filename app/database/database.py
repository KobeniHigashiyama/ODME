import os
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get database URLs from environment
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./mythological_anomalies.db")
SYNC_DATABASE_URL = os.getenv("SYNC_DATABASE_URL", "sqlite:///./mythological_anomalies.db")
# U can chose witch engine u want  async or sync , for this projecst better sync
# Create async engine
engine = create_async_engine(
    DATABASE_URL,
    echo=False,  # Set to False for production
)

# Create async session factory
AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False
)

Base = declarative_base()


async def get_async_db():
    """Async database dependency"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()


# Keep sync version for compatibility during migration
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

sync_engine = create_engine(
    SYNC_DATABASE_URL,
    connect_args={"check_same_thread": False}
)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=sync_engine)

def get_db():
    """Sync database dependency (legacy)"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

