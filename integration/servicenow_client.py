import requests
try:
    from .config import SERVICENOW_INSTANCE, SERVICENOW_USER, SERVICENOW_PASS
except ImportError:
    from integration.config import SERVICENOW_INSTANCE, SERVICENOW_USER, SERVICENOW_PASS

if not SERVICENOW_INSTANCE or not SERVICENOW_USER or not SERVICENOW_PASS:
    raise EnvironmentError("SERVICENOW_INSTANCE, SERVICENOW_USER, and SERVICENOW_PASS must be set in environment variables.")

def create_incident(short_description, description, priority="3"):
    url = f"{SERVICENOW_INSTANCE}/api/now/table/incident"
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    payload = {
        "short_description": short_description,
        "description": description,
        "priority": priority
    }
    response = requests.post(url, auth=(SERVICENOW_USER, SERVICENOW_PASS), headers=headers, json=payload)
    response.raise_for_status()
    return response.json()["result"]["sys_id"]

def update_incident(sys_id, state, close_notes):
    url = f"{SERVICENOW_INSTANCE}/api/now/table/incident/{sys_id}"
    headers = {"Content-Type": "application/json", "Accept": "application/json"}
    payload = {
        "state": state,            # e.g., 7 = Closed
        "close_notes": close_notes
    }
    response = requests.patch(url, auth=(SERVICENOW_USER, SERVICENOW_PASS), headers=headers, json=payload)
    response.raise_for_status()
    return response.json()

def get_closed_incidents(sys_id):
    """
    Fetch a ServiceNow incident by sys_id and return it if its state is '7' (Closed), else return None.
    """
    url = f"{SERVICENOW_INSTANCE}/api/now/table/incident/{sys_id}"
    headers = {"Accept": "application/json"}
    response = requests.get(url, auth=(SERVICENOW_USER, SERVICENOW_PASS), headers=headers)
    response.raise_for_status()
    result = response.json().get("result")
    if result and result.get("state") == "7":
        return result
    return None 