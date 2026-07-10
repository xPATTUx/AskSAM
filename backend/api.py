import os
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .freshdesk_client import FreshdeskClient
from .main_sync import MainSync
from .database import fetch_logs, log_action
from .models import Ticket
from typing import List
import datetime
from dotenv import load_dotenv
load_dotenv()

app = FastAPI()

# Allow CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

USE_MOCK_DATA = os.getenv('USE_MOCK_DATA', 'false').lower() == 'true'

mock_tickets = [
    {
        "id": 1,
        "subject": "Citrix not launching",
        "description": "User unable to launch Citrix.",
        "status": "Open",
        "category": "Citrix",
        "priority": "High",
        "assigned_to": "Automation",
        "created_at": datetime.datetime.now(),
        "updated_at": datetime.datetime.now(),
    },
    {
        "id": 2,
        "subject": "Outlook cache issue",
        "description": "Outlook is slow, possible cache corruption.",
        "status": "Open",
        "category": "Outlook",
        "priority": "Medium",
        "assigned_to": "IT Admin",
        "created_at": datetime.datetime.now(),
        "updated_at": datetime.datetime.now(),
    },
]

@app.get("/tickets", response_model=List[Ticket])
def get_tickets():
    if USE_MOCK_DATA:
        return mock_tickets
    client = FreshdeskClient()
    tickets = client.fetch_tickets()
    # Map to Ticket model
    return [
        Ticket(
            id=t["id"],
            subject=t.get("subject", ""),
            description=t.get("description"),
            status=str(t.get("status")),
            category=t.get("category"),
            priority=t.get("priority"),
            assigned_to=t.get("responder_id"),
            created_at=t.get("created_at", datetime.datetime.now()),
            updated_at=t.get("updated_at", datetime.datetime.now()),
        ) for t in tickets
    ]

@app.post("/heal/{ticket_id}")
def heal_ticket(ticket_id: int):
    try:
        sync = MainSync()
        # For demo, just run the orchestrator (could be improved to run for a single ticket)
        sync.run()
        log_action(ticket_id, "Manual heal triggered via API")
        return {"status": "healing triggered"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
def get_stats():
    logs = fetch_logs(100)
    resolved_count = sum(1 for l in logs if "resolved" in l[2].lower())
    automation_count = sum(1 for l in logs if "automation" in l[2].lower())
    return {
        "resolved_per_hour": resolved_count,  # For demo, just count
        "automation_count": automation_count,
        "total_logs": len(logs),
    } 