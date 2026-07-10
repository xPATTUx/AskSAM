import os
import requests
from typing import List, Dict, Any, Optional

FRESHDESK_API_KEY = os.getenv('FRESHDESK_API_KEY')
FRESHDESK_DOMAIN = os.getenv('FRESHDESK_DOMAIN')

if not FRESHDESK_API_KEY or not FRESHDESK_DOMAIN:
    raise EnvironmentError("FRESHDESK_API_KEY and FRESHDESK_DOMAIN must be set in environment variables.")

class FreshdeskClient:
    def __init__(self):
        self.api_key = FRESHDESK_API_KEY
        self.domain = FRESHDESK_DOMAIN
        self.base_url = f"https://{self.domain}/api/v2"
        self.session = requests.Session()
        # Ensure both are str, not None
        self.session.auth = (str(self.api_key), 'X')
        self.session.headers.update({'Content-Type': 'application/json'})

    def fetch_tickets(self, status: Optional[str] = None) -> List[Dict[str, Any]]:
        url = f"{self.base_url}/tickets"
        params = {}
        if status:
            params['status'] = status
        response = self.session.get(url, params=params)
        response.raise_for_status()
        return response.json()

    def update_ticket(self, ticket_id: int, data: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self.base_url}/tickets/{ticket_id}"
        response = self.session.put(url, json=data)
        response.raise_for_status()
        return response.json()

    def add_note_to_ticket(self, ticket_id: int, note: str, private: bool = True) -> Dict[str, Any]:
        url = f"{self.base_url}/tickets/{ticket_id}/notes"
        data = {"body": note, "private": private}
        response = self.session.post(url, json=data)
        response.raise_for_status()
        return response.json() 