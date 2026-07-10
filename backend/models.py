from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class Ticket(BaseModel):
    id: int
    subject: str
    description: Optional[str]
    status: str
    category: Optional[str]
    priority: Optional[str]
    assigned_to: Optional[str]
    created_at: datetime
    updated_at: datetime

class Incident(BaseModel):
    sys_id: str
    short_description: str
    description: Optional[str]
    state: str
    assigned_to: Optional[str]
    created_at: datetime
    updated_at: datetime

class AuditLogEntry(BaseModel):
    ticket_id: int
    timestamp: datetime
    action: str
    details: Optional[str] 