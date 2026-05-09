import streamlit as st
import pandas as pd
import os
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="Email Automation Dashboard",
    page_icon="📧",
    layout="wide"
)

# Title
st.title("📧 Email Automation & Reminder System")
st.markdown("Python-Based Productivity & Reminder Automation Dashboard")

# Sidebar
st.sidebar.header("Dashboard Menu")
menu = st.sidebar.selectbox(
    "Select Option",
    [
        "Overview",
        "View Contacts",
        "View Reminders",
        "Reports",
        "Logs"
    ]
)

# File Paths
CONTACTS_FILE = "data/contacts.csv"
REMINDERS_FILE = "data/reminders.csv"
REPORT_FILE = "outputs/email_report.csv"
LOG_FILE = "logs/email_logs.log"

# Overview
if menu == "Overview":

    st.subheader("System Overview")

    col1, col2, col3 = st.columns(3)

    contacts_count = 0
    reminders_count = 0
    reports_count = 0

    if os.path.exists(CONTACTS_FILE):
        contacts_df = pd.read_csv(CONTACTS_FILE)
        contacts_count = len(contacts_df)

    if os.path.exists(REMINDERS_FILE):
        reminders_df = pd.read_csv(REMINDERS_FILE)
        reminders_count = len(reminders_df)

    if os.path.exists(REPORT_FILE):
        reports_df = pd.read_csv(REPORT_FILE)
        reports_count = len(reports_df)

    col1.metric("Contacts", contacts_count)
    col2.metric("Reminders", reminders_count)
    col3.metric("Reports", reports_count)

    st.info("This dashboard simulates a professional email automation system.")

# Contacts
elif menu == "View Contacts":

    st.subheader("Contacts Dataset")

    if os.path.exists(CONTACTS_FILE):
        contacts_df = pd.read_csv(CONTACTS_FILE)
        st.dataframe(contacts_df, use_container_width=True)

# Reminders
elif menu == "View Reminders":

    st.subheader("Reminder Dataset")

    if os.path.exists(REMINDERS_FILE):
        reminders_df = pd.read_csv(REMINDERS_FILE)
        st.dataframe(reminders_df, use_container_width=True)

# Reports
elif menu == "Reports":

    st.subheader("Generated Reports")

    if os.path.exists(REPORT_FILE):

        report_df = pd.read_csv(REPORT_FILE)

        st.dataframe(report_df, use_container_width=True)

        st.download_button(
            label="Download Report",
            data=report_df.to_csv(index=False),
            file_name="email_report.csv",
            mime="text/csv"
        )

    else:
        st.warning("No report generated yet")

# Logs
elif menu == "Logs":

    st.subheader("System Logs")

    if os.path.exists(LOG_FILE):

        with open(LOG_FILE, "r") as file:
            logs = file.read()

        st.text_area(
            "Application Logs",
            logs,
            height=400
        )

    else:
        st.warning("No logs available")

# Footer
st.markdown("---")
st.caption(f"Generated on: {datetime.now()}")