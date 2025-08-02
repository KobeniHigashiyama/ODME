from datetime import datetime
from typing import List, Optional
from pydantic import BaseModel, Field


class AnomalyAttributeCreate(BaseModel):
    key: str = Field(..., description="Attribute name")
    value: str = Field(..., description="Attribute value")


class AnomalyCreate(BaseModel):
    category: str = Field(..., description="Anomaly category")
    location: str = Field(..., description="Detection location")
    detection_time: datetime = Field(..., description="Detection time")
    attributes: List[AnomalyAttributeCreate] = Field(..., description="List of attributes")


class AnomalyAttributeResponse(BaseModel):
    id: str
    key: str
    value: str
    
    class Config:
        from_attributes = True


class AnomalyResponse(BaseModel):
    id: str
    category: str
    location: str
    detection_time: datetime
    threat_level: int
    is_resolved: bool
    attributes: List[AnomalyAttributeResponse]
    
    class Config:
        from_attributes = True


class AgentReportCreate(BaseModel):
    agent_name: str = Field(..., description="Agent name")
    report_summary: str = Field(..., description="Brief report description")


class AgentReportResponse(BaseModel):
    id: str
    agent_name: str
    report_time: datetime
    report_summary: str
    
    class Config:
        from_attributes = True


class AnomalyDetailResponse(BaseModel):
    id: str
    category: str
    location: str
    detection_time: datetime
    threat_level: int
    is_resolved: bool
    attributes: List[AnomalyAttributeResponse]
    agent_reports: List[AgentReportResponse]
    
    class Config:
        from_attributes = True


class SummaryResponse(BaseModel):
    total_anomalies: int
    unresolved_anomalies: int
    most_common_category: Optional[str]
    average_threat_level: Optional[float] 