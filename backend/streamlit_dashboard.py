import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from datetime import datetime

API_URL = "http://localhost:8000"

st.set_page_config(
    page_title="Sam&Co IT Support Dashboard",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("Sam&Co IT Support Automation Dashboard")

# Sidebar for manual actions
st.sidebar.header("Manual Actions")
refresh = st.sidebar.button("🔄 Refresh Tickets")

# Fetch tickets
def fetch_tickets():
    try:
        resp = requests.get(f"{API_URL}/tickets")
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        st.error(f"Error fetching tickets: {e}")
        return []

def fetch_stats():
    try:
        resp = requests.get(f"{API_URL}/stats")
        resp.raise_for_status()
        return resp.json()
    except Exception as e:
        st.error(f"Error fetching stats: {e}")
        return {}

tickets = fetch_tickets() if refresh or 'tickets' not in st.session_state else st.session_state['tickets']
st.session_state['tickets'] = tickets

stats = fetch_stats()

# Metrics
col1, col2, col3 = st.columns(3)
col1.metric("Tickets Resolved (per hour)", stats.get("resolved_per_hour", 0))
col2.metric("Automation Actions", stats.get("automation_count", 0))
col3.metric("Total Audit Logs", stats.get("total_logs", 0))

# Chart: Tickets Resolved per Hour (mocked for now)
if tickets:
    df = pd.DataFrame(tickets)
    df['created_at'] = pd.to_datetime(df['created_at'])
    df['hour'] = df['created_at'].dt.hour
    chart_data = df.groupby('hour').size().reset_index(name='Tickets Resolved')
    fig = px.bar(chart_data, x='hour', y='Tickets Resolved', title='Tickets Resolved per Hour', color_discrete_sequence=['#2563eb'])
    st.plotly_chart(fig, use_container_width=True)

# Table: Open Tickets
st.subheader("Current Open Tickets")
if tickets:
    df = pd.DataFrame(tickets)
    df_display = df[["id", "subject", "status", "category", "priority", "assigned_to"]]
    st.dataframe(df_display, use_container_width=True)
    # Manual heal action
    selected = st.selectbox("Select Ticket to Heal", df["id"])
    if st.button("Run Self-Healing Script for Selected Ticket"):
        try:
            resp = requests.post(f"{API_URL}/heal/{selected}")
            resp.raise_for_status()
            st.success(f"Healing triggered for ticket {selected}")
        except Exception as e:
            st.error(f"Error triggering healing: {e}")
else:
    st.info("No tickets to display.")

st.markdown("---")
st.caption("© Sam&Co Law Firm | Professional IT Automation Dashboard") 