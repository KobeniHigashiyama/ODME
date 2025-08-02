import uuid
from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Boolean, Text, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
from app.database.database import Base


class Anomaly(Base):
    __tablename__ = "anomalies"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    category = Column(String, nullable=False)
    location = Column(String, nullable=False)
    detection_time = Column(DateTime, nullable=False, default=datetime.utcnow)
    threat_level = Column(Integer, nullable=False, default=0)
    is_resolved = Column(Boolean, nullable=False, default=False)
    
    # Relat
    attributes = relationship("AnomalyAttribute", back_populates="anomaly", cascade="all, delete-orphan")
    agent_reports = relationship("AgentReport", back_populates="anomaly", cascade="all, delete-orphan")


class AnomalyAttribute(Base):
    __tablename__ = "anomaly_attributes"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    anomaly_id = Column(String, ForeignKey("anomalies.id"), nullable=False)
    key = Column(String, nullable=False)
    value = Column(String, nullable=False)
    
    # Relat
    anomaly = relationship("Anomaly", back_populates="attributes")


class AgentReport(Base):
    __tablename__ = "agent_reports"
    
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    anomaly_id = Column(String, ForeignKey("anomalies.id"), nullable=False)
    agent_name = Column(String, nullable=False)
    report_time = Column(DateTime, nullable=False, default=datetime.utcnow)
    report_summary = Column(Text, nullable=False)
    
    # Relat
    anomaly = relationship("Anomaly", back_populates="agent_reports") 