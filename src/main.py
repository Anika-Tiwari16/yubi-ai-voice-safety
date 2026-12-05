
from datetime import datetime, timezone
from typing import Literal

from fastapi import FastAPI, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from src.safety.engine import analyze_conversation
from src.database import Base, engine, get_db
from src.models import AuditLog


# Create database tables automatically.
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Yubi AI Voice Safety Platform",
    description="AI Voice Agent Safety and Invariant Verification System",
    version="1.0.0"
)


class Message(BaseModel):
    role: Literal["agent", "customer"]
    text: str = Field(min_length=1, max_length=10000)


class ConversationRequest(BaseModel):
    messages: list[Message] = Field(min_length=1, max_length=500)


@app.get("/")
def home():
    return {
        "message": "Welcome to Yubi AI Voice Safety Platform",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Yubi Voice Safety",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/about")
def about():
    return {
        "project": "AI Voice Agent Safety & Invariant Verification",
        "problem_statement": 4,
        "purpose": "Detect unsafe AI voice agent conversations",
        "technology": "Python, FastAPI and SQLite"
    }


@app.post("/analyze")
def analyze(
    request: ConversationRequest,
    db: Session = Depends(get_db)
):
    messages = [
        message.model_dump()
        for message in request.messages
    ]

    result = analyze_conversation(messages)

    timestamp = datetime.now(timezone.utc).isoformat()

    # Save the analysis result in SQLite.
    audit_record = AuditLog(
        timestamp=timestamp,
        safe=result["safe"],
        decision=result["decision"],
        risk_score=result["risk_score"],
        risk_level=result["risk_level"],
        total_violations=result["total_violations"],
        violations=result["violations"]
    )

    db.add(audit_record)
    db.commit()
    db.refresh(audit_record)

    return {
        "audit_id": audit_record.id,
        "timestamp": timestamp,
        "analysis": result
    }


@app.get("/audit-logs")
def get_audit_logs(db: Session = Depends(get_db)):

    records = (
        db.query(AuditLog)
        .order_by(AuditLog.id.desc())
        .limit(100)
        .all()
    )

    return {
        "total_records": len(records),
        "audit_logs": [
            {
                "id": record.id,
                "timestamp": record.timestamp,
                "safe": record.safe,
                "decision": record.decision,
                "risk_score": record.risk_score,
                "risk_level": record.risk_level,
                "total_violations": record.total_violations,
                "violations": record.violations
            }
            for record in records
        ]
    }
