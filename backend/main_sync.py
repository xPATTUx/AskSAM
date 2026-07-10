import time
from .freshdesk_client import FreshdeskClient
from .servicenow_client import ServiceNowClient
from .database import log_action
import importlib
from dotenv import load_dotenv
load_dotenv()

# Keywords to automation script mapping
KEYWORD_SCRIPT_MAP = {
    'citrix': 'restart_citrix',
    'outlook': 'clear_outlook_cache',
    'vpn': 'reset_vpn_token',
}

SCRIPT_PATH = 'automation_scripts.'

class MainSync:
    def __init__(self):
        self.freshdesk = FreshdeskClient()
        self.servicenow = ServiceNowClient()

    def run(self):
        tickets = self.freshdesk.fetch_tickets(status=None)
        for ticket in tickets:
            ticket_id = ticket['id']
            subject = ticket.get('subject', '').lower()
            description = ticket.get('description', '').lower() if ticket.get('description') else ''
            # Check if already processed (could be improved with a status or audit log check)
            # For demo, process all tickets
            matched_script = None
            for keyword, script in KEYWORD_SCRIPT_MAP.items():
                if keyword in subject or keyword in description:
                    matched_script = script
                    break
            if matched_script:
                # Run automation script
                module = importlib.import_module(SCRIPT_PATH + matched_script)
                func = getattr(module, matched_script)
                if matched_script == 'reset_vpn_token':
                    func()  # Could pass user info if available
                else:
                    func()
                log_action(ticket_id, f"Ran automation: {matched_script}")
                self.freshdesk.add_note_to_ticket(ticket_id, f"Self-healing script '{matched_script}' executed.")
            # Push to ServiceNow
            incident_data = {
                'short_description': ticket.get('subject'),
                'description': ticket.get('description'),
                'category': ticket.get('category'),
                'priority': ticket.get('priority'),
            }
            sn_response = self.servicenow.create_incident(incident_data)
            log_action(ticket_id, "Pushed to ServiceNow", str(sn_response))
            # Update Freshdesk with status
            self.freshdesk.update_ticket(ticket_id, {'status': 4})  # 4 = Resolved
            log_action(ticket_id, "Marked as resolved in Freshdesk")

if __name__ == "__main__":
    sync = MainSync()
    sync.run() 