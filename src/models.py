
from sqlalchemy import Column, Integer, String, Boolean, JSON
from src.database import Base


class AuditLog(Base):
    __tablename__ = "audit_logs"

    id = Column(Integer, primary_key=True, index=True)
    timestamp = Column(String, nullable=False)
    safe = Column(Boolean, nullable=False)
    decision = Column(String, nullable=False)
    risk_score = Column(Integer, nullable=False)
    risk_level = Column(String, nullable=False)
    total_violations = Column(Integer, nullable=False)
    violations = Column(JSON, nullable=False)
