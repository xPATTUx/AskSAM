# Sam&Co IT Support Automation System

## Overview

This project is an internal IT support automation system for Sam&Co law firm. It integrates Freshdesk (ticket intake) with ServiceNow (backend ITSM), includes automation scripts for self-healing actions, and provides a React-based dashboard UI for IT admins.

---

## Features

- **Ticket Intake:** Fetch and update tickets from Freshdesk.
- **ITSM Integration:** Create/update incidents in ServiceNow.
- **Self-Healing Automation:** Run Python/PowerShell scripts for common issues (Citrix, Outlook, VPN, iManage).
- **Dashboard UI:** Live ticket status, anomaly counts, manual triggers, and professional design.
- **Audit Logging:** All actions logged for compliance.

---

## Folder Structure

```
AI Self Healing/
│
├── backend/
│   ├── automation_scripts/
│   │   ├── restart_citrix.py
│   │   ├── clear_outlook_cache.py
│   │   └── reset_vpn_token.py
│   ├── freshdesk_client.py
│   ├── servicenow_client.py
│   ├── main_sync.py
│   ├── api.py
│   ├── models.py
│   ├── database.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   │   ├── TicketTable.tsx
│   │   │   ├── TicketChart.tsx
│   │   │   └── HealButton.tsx
│   │   ├── App.tsx
│   │   ├── index.tsx
│   │   └── ...
│   ├── public/
│   ├── tailwind.config.js
│   ├── package.json
│   └── ...
│
├── docker-compose.yml
├── .env.example
└── README.md
```

---

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repo-url>
cd "AI Self Healing"
```

### 2. Environment Variables

Copy `.env.example` to `.env` and fill in your credentials:

```
FRESHDESK_API_KEY=your_freshdesk_api_key
FRESHDESK_DOMAIN=yourdomain.freshdesk.com
SERVICENOW_USER=your_servicenow_user
SERVICENOW_PASS=your_servicenow_password
SERVICENOW_INSTANCE=your_instance.service-now.com
```

### 3. Running Locally

#### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn api:app --reload
```

#### Frontend

```bash
cd frontend
npm install
npm start
```

### 4. Docker Compose (Recommended)

```bash
docker-compose up --build
```

This will start both backend and frontend services, networked together.

---

## Deployment Notes

- **Security:** Never commit `.env` or credentials. Use environment variables for all secrets.
- **Auditability:** All actions are logged in `backend/audit_log.db` (SQLite) or `audit_log.json`.
- **Production:** Set environment variables in your deployment environment. Use `docker-compose` for orchestration.

---

## API Endpoints

- `GET /tickets` — List current tickets
- `POST /heal/{ticket_id}` — Trigger healing script for a ticket
- `GET /stats` — Get anomaly counts and metrics

---

## Mock Data

If real APIs are unavailable, set `USE_MOCK_DATA=true` in `.env` to use sample data for testing.

---

## License

Internal use only. © Sam&Co Law Firm 