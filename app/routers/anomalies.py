from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.database.database import get_async_db
from app.schemas.schemas import (
    AnomalyCreate, AnomalyResponse, AnomalyDetailResponse, 
    AgentReportCreate, AgentReportResponse, SummaryResponse
)
from app.services.crud_service import AnomalyCRUDService, AgentReportCRUDService

router = APIRouter(prefix="/anomalies", tags=["anomalies"])


@router.post("/ingest", response_model=AnomalyResponse, status_code=status.HTTP_201_CREATED)
async def ingest_anomaly(
    anomaly_data: AnomalyCreate, 
    db: AsyncSession = Depends(get_async_db)
):
    """
    Accepts new anomaly report from external network.
    """
    try:
        anomaly = await AnomalyCRUDService.create_anomaly(db, anomaly_data)
        return anomaly
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating anomaly: {str(e)}"
        )


@router.get("", response_model=List[AnomalyResponse])
async def get_anomalies(
    category: Optional[str] = None,
    min_threat: Optional[int] = None,
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_async_db)
):
    """
    Gets list of anomalies with optional filtering.
    """
    anomalies = await AnomalyCRUDService.get_anomalies(
        db, category=category, min_threat=min_threat, skip=skip, limit=limit
    )
    return anomalies


@router.get("/summary", response_model=SummaryResponse)
async def get_summary(db: AsyncSession = Depends(get_async_db)):
    """
    Provides summary overview for ODME main dashboard.
    """
    summary_data = await AnomalyCRUDService.get_summary(db)
    return SummaryResponse(**summary_data)


@router.get("/{anomaly_id}", response_model=AnomalyDetailResponse)
async def get_anomaly_detail(
    anomaly_id: str, 
    db: AsyncSession = Depends(get_async_db)
):
    """
    Gets detailed information about an anomaly.
    """
    anomaly = await AnomalyCRUDService.get_anomaly_by_id(db, anomaly_id)
    if not anomaly:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Anomaly not found"
        )
    
    return anomaly


@router.post("/{anomaly_id}/reports", response_model=AgentReportResponse, status_code=status.HTTP_201_CREATED)
async def add_agent_report(
    anomaly_id: str,
    report_data: AgentReportCreate,
    db: AsyncSession = Depends(get_async_db)
):
    """
    Adds agent report to existing anomaly.
    """
    try:
        report = await AgentReportCRUDService.create_agent_report(
            db, anomaly_id, report_data
        )
        return report
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error creating report: {str(e)}"
        )


@router.post("/{anomaly_id}/resolve", response_model=AnomalyResponse)
async def resolve_anomaly(
    anomaly_id: str, 
    db: AsyncSession = Depends(get_async_db)
):
    """
    Marks anomaly as resolved.
    """
    try:
        anomaly = await AnomalyCRUDService.resolve_anomaly(db, anomaly_id)
        if not anomaly:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Anomaly not found"
            )
        return anomaly
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error resolving anomaly: {str(e)}"
        ) 