from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Dict, Any

class ApplicationCreatedEvent(BaseModel):
    event_id: UUID
    event_type: str = "application.created"
    event_version: str = "1.0"
    timestamp: datetime
    data: Dict[str, Any]
    
    class Config:
        from_attributes = True