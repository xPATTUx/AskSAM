import requests
try:
    from .config import FRESHDESK_DOMAIN, FRESHDESK_API_KEY
except ImportError:
    from integration.config import FRESHDESK_DOMAIN, FRESHDESK_API_KEY

if not FRESHDESK_DOMAIN or not FRESHDESK_API_KEY:
    raise EnvironmentError("FRESHDESK_API_KEY and FRESHDESK_DOMAIN must be set in environment variables.")

BASE_URL = f"https://{FRESHDESK_DOMAIN}.freshdesk.com/api/v2"

def get_new_tickets():
    url = f"{BASE_URL}/tickets?order_by=created_at&sort=asc"
    response = requests.get(url, auth=(FRESHDESK_API_KEY, "X"))
    response.raise_for_status()
    tickets = response.json()
    # Filter tickets that are new
    return [t for t in tickets if t["status"] == 2]  # 2 = Open

def update_ticket_status(ticket_id, status=4):
    """
    Update the status of a Freshdesk ticket. Default status=4 (Resolved).
    """
    url = f"{BASE_URL}/tickets/{ticket_id}"
    payload = {"status": status}
    response = requests.put(url, auth=(FRESHDESK_API_KEY, "X"), json=payload)
    response.raise_for_status()
    return response.json() 