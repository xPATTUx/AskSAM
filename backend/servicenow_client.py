import os
import requests
from typing import Dict, Any

SERVICENOW_USER = os.getenv('SERVICENOW_USER')
SERVICENOW_PASS = os.getenv('SERVICENOW_PASS')
SERVICENOW_INSTANCE = os.getenv('SERVICENOW_INSTANCE')

if not SERVICENOW_USER or not SERVICENOW_PASS or not SERVICENOW_INSTANCE:
    raise EnvironmentError("SERVICENOW_USER, SERVICENOW_PASS, and SERVICENOW_INSTANCE must be set in environment variables.")

class ServiceNowClient:
    def __init__(self):
        self.user = str(SERVICENOW_USER)
        self.password = str(SERVICENOW_PASS)
        self.instance = str(SERVICENOW_INSTANCE)
        self.base_url = f"https://{self.instance}/api/now/table/incident"
        self.session = requests.Session()
        self.session.auth = (self.user, self.password)
        self.session.headers.update({'Content-Type': 'application/json', 'Accept': 'application/json'})

    def create_incident(self, data: Dict[str, Any]) -> Dict[str, Any]:
        response = self.session.post(self.base_url, json=data)
        response.raise_for_status()
        return response.json()

    def update_incident(self, sys_id: str, data: Dict[str, Any]) -> Dict[str, Any]:
        url = f"{self.base_url}/{sys_id}"
        response = self.session.patch(url, json=data)
        response.raise_for_status()
        return response.json() 