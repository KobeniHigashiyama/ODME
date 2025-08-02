from typing import List, Optional
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import func, desc, select
from sqlalchemy.orm import selectinload

from app.models.models import Anomaly, AnomalyAttribute, AgentReport
from app.schemas.schemas import AnomalyCreate, AgentReportCreate
from app.services.threat_calculator import ThreatCalculator


class AnomalyCRUDService:
    """CRUD service for anomaly operations"""
    
    @staticmethod
    async def create_anomaly(
        db: AsyncSession, 
        anomaly_data: AnomalyCreate
    ) -> Anomaly:
        """Create new anomaly with attributes"""
        try:
            # Calculate threat level
            threat_level = ThreatCalculator.calculate_threat_level(
                anomaly_data.category, anomaly_data.attributes
            )
            
            # Create anomaly
            anomaly = Anomaly(
                category=anomaly_data.category,
                location=anomaly_data.location,
                detection_time=anomaly_data.detection_time,
                threat_level=threat_level,
                is_resolved=False
            )
            
            db.add(anomaly)
            await db.flush()  # Get anomaly ID
            
            # Create attributes
            for attribute_data in anomaly_data.attributes:
                attribute = AnomalyAttribute(
                    anomaly_id=anomaly.id,
                    key=attribute_data.key,
                    value=attribute_data.value
                )
                db.add(attribute)
            
            await db.commit()
            
            # Reload anomaly with attributes
            query = select(Anomaly).options(selectinload(Anomaly.attributes)).where(Anomaly.id == anomaly.id)
            result = await db.execute(query)
            return result.scalar_one()
            
        except Exception as e:
            await db.rollback()
            raise e
    
    @staticmethod
    async def get_anomalies(
        db: AsyncSession,
        category: Optional[str] = None,
        min_threat: Optional[int] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Anomaly]:
        """Get list of anomalies with optional filtering"""
        query = select(Anomaly).options(selectinload(Anomaly.attributes))
        
        if category:
            query = query.where(Anomaly.category == category)
        
        if min_threat is not None:
            query = query.where(Anomaly.threat_level >= min_threat)
        
        query = query.offset(skip).limit(limit)
        
        result = await db.execute(query)
        return result.scalars().unique().all()
    
    @staticmethod
    async def get_anomaly_by_id(
        db: AsyncSession, 
        anomaly_id: str
    ) -> Optional[Anomaly]:
        """Get anomaly by ID with all related data"""
        query = select(Anomaly).options(
            selectinload(Anomaly.attributes),
            selectinload(Anomaly.agent_reports)
        ).where(Anomaly.id == anomaly_id)
        
        result = await db.execute(query)
        return result.scalar_one_or_none()
    
    @staticmethod
    async def get_summary(db: AsyncSession) -> dict:
        """Get summary statistics"""
        # Total anomalies
        total_query = select(func.count(Anomaly.id))
        total_result = await db.execute(total_query)
        total_anomalies = total_result.scalar()
        
        # Unresolved anomalies
        unresolved_query = select(func.count(Anomaly.id)).where(Anomaly.is_resolved == False)
        unresolved_result = await db.execute(unresolved_query)
        unresolved_anomalies = unresolved_result.scalar()
        
        # Most common category
        category_query = select(
            Anomaly.category, 
            func.count(Anomaly.id).label('count')
        ).group_by(Anomaly.category).order_by(desc('count'))
        category_result = await db.execute(category_query)
        most_common_category_result = category_result.first()
        most_common_category = most_common_category_result.category if most_common_category_result else None
        
        # Average threat level of unresolved anomalies
        avg_query = select(func.avg(Anomaly.threat_level)).where(Anomaly.is_resolved == False)
        avg_result = await db.execute(avg_query)
        average_threat_result = avg_result.scalar()
        average_threat_level = float(average_threat_result) if average_threat_result else None
        
        return {
            "total_anomalies": total_anomalies,
            "unresolved_anomalies": unresolved_anomalies,
            "most_common_category": most_common_category,
            "average_threat_level": average_threat_level
        }
    
    @staticmethod
    async def resolve_anomaly(
        db: AsyncSession, 
        anomaly_id: str
    ) -> Optional[Anomaly]:
        """Mark anomaly as resolved"""
        query = select(Anomaly).where(Anomaly.id == anomaly_id)
        result = await db.execute(query)
        anomaly = result.scalar_one_or_none()
        
        if not anomaly:
            return None
        
        if anomaly.is_resolved:
            raise ValueError("Anomaly is already resolved")
        
        anomaly.is_resolved = True
        await db.commit()
        
        # Reload anomaly with attributes
        query = select(Anomaly).options(selectinload(Anomaly.attributes)).where(Anomaly.id == anomaly.id)
        result = await db.execute(query)
        return result.scalar_one()


class AgentReportCRUDService:
    """CRUD service for agent report operations"""
    
    @staticmethod
    async def create_agent_report(
        db: AsyncSession,
        anomaly_id: str,
        report_data: AgentReportCreate
    ) -> AgentReport:
        """Create new agent report"""
        # Check if anomaly exists
        anomaly_query = select(Anomaly).where(Anomaly.id == anomaly_id)
        anomaly_result = await db.execute(anomaly_query)
        anomaly = anomaly_result.scalar_one_or_none()
        
        if not anomaly:
            raise ValueError("Anomaly not found")
        
        # Create agent report
        report = AgentReport(
            anomaly_id=anomaly_id,
            agent_name=report_data.agent_name,
            report_summary=report_data.report_summary
        )
        
        db.add(report)
        await db.commit()
        await db.refresh(report)
        
        return report
    
    @staticmethod
    async def get_agent_reports_by_anomaly_id(
        db: AsyncSession,
        anomaly_id: str
    ) -> List[AgentReport]:
        """Get all agent reports for specific anomaly"""
        query = select(AgentReport).where(AgentReport.anomaly_id == anomaly_id)
        result = await db.execute(query)
        return result.scalars().all() 