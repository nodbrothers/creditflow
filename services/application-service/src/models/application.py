from sqlalchemy import Column, String, Integer, Numeric, DateTime, Text
from sqlalchemy.dialects.postgresql import UUID
import uuid
from datetime import datetime
from src.database.session import Base

class Application(Base):
    __tablename__ = "applications"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    client_first_name = Column(String(100), nullable=False)
    client_last_name = Column(String(100), nullable=False)
    client_email = Column(String(150), nullable=False)
    client_phone = Column(String(20), nullable=False)
    passport_number = Column(String(20), nullable=False)
    income_amount = Column(Numeric(15, 2), nullable=False)
    requested_amount = Column(Numeric(15, 2), nullable=False)
    loan_term = Column(Integer, nullable=False)
    status = Column(String(50), default="NEW")
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class ApplicationStatusHistory(Base):
    __tablename__ = "application_status_history"
    __table_args__ = {"schema": "applications"}
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    application_id = Column(UUID(as_uuid=True), nullable=False)
    status = Column(String(50), nullable=False)
    changed_at = Column(DateTime, default=datetime.utcnow)
    reason = Column(Text)