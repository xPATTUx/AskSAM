import sqlite3
from .freshdesk_client import get_new_tickets, update_ticket_status
from .servicenow_client import create_incident, update_incident

DB_PATH = "integration/sync_mapping.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS ticket_map (
        freshdesk_id INTEGER PRIMARY KEY,
        servicenow_sys_id TEXT NOT NULL,
        last_synced_state TEXT
    )''')
    conn.commit()
    conn.close()

def store_mapping(freshdesk_id, servicenow_sys_id, state):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''INSERT OR REPLACE INTO ticket_map (freshdesk_id, servicenow_sys_id, last_synced_state)
                 VALUES (?, ?, ?)''', (freshdesk_id, servicenow_sys_id, state))
    conn.commit()
    conn.close()

def get_all_mappings():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT freshdesk_id, servicenow_sys_id, last_synced_state FROM ticket_map')
    rows = c.fetchall()
    conn.close()
    return rows

def get_mapping_by_sys_id(sys_id):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT freshdesk_id FROM ticket_map WHERE servicenow_sys_id = ?', (sys_id,))
    row = c.fetchone()
    conn.close()
    return row[0] if row else None

def sync_freshdesk_to_servicenow():
    tickets = get_new_tickets()
    for t in tickets:
        short_desc = f"[Freshdesk #{t['id']}] {t['subject']}"
        description = t['description_text']
        priority = str(t['priority'])
        try:
            sys_id = create_incident(short_desc, description, priority)
            store_mapping(t['id'], sys_id, 'open')
            print(f"✅ Synced Freshdesk Ticket #{t['id']} to ServiceNow Incident {sys_id}")
        except Exception as e:
            print(f"❌ Failed to sync ticket {t['id']}: {e}")

def sync_servicenow_to_freshdesk():
    from .servicenow_client import get_closed_incidents
    mappings = get_all_mappings()
    for freshdesk_id, servicenow_sys_id, last_state in mappings:
        incident = get_closed_incidents(servicenow_sys_id)
        if incident and incident['state'] == '7' and last_state != '7':  # 7 = Closed
            try:
                update_ticket_status(freshdesk_id, status=4)  # 4 = Resolved
                store_mapping(freshdesk_id, servicenow_sys_id, '7')
                print(f"✅ Updated Freshdesk Ticket #{freshdesk_id} to Resolved (ServiceNow {servicenow_sys_id} closed)")
            except Exception as e:
                print(f"❌ Failed to update Freshdesk Ticket #{freshdesk_id}: {e}")

if __name__ == "__main__":
    init_db()
    sync_freshdesk_to_servicenow()
    sync_servicenow_to_freshdesk() 