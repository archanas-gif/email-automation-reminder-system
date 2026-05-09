import pandas as pd
from datetime import datetime

from src.template_manager import load_template
from src.template_manager import personalize_template
from src.email_sender import send_email
from src.report_generator import generate_report
from src.scheduler import start_scheduler
from src.utils import setup_logging

# File Paths
CONTACTS_FILE = "data/contacts.csv"
REMINDERS_FILE = "data/reminders.csv"
TEMPLATE_FILE = "templates/email_template.txt"
REPORT_FILE = "outputs/email_report.csv"



def process_reminders():
    """
    Main automation workflow.
    """

    print("Running Reminder Automation...")

    contacts_df = pd.read_csv(CONTACTS_FILE)
    reminders_df = pd.read_csv(REMINDERS_FILE)

    template = load_template(TEMPLATE_FILE)

    report_data = []

    for _, reminder in reminders_df.iterrows():

        matched_user = contacts_df[
            contacts_df["email"] == reminder["email"]
        ]

        if matched_user.empty:
            continue

        user = matched_user.iloc[0]

        personalized_email = personalize_template(
            template,
            user,
            reminder
        )

        status = send_email(
            reminder["email"],
            reminder["subject"],
            personalized_email
        )

        report_data.append({
            "name": user["name"],
            "email": reminder["email"],
            "subject": reminder["subject"],
            "status": status,
            "timestamp": datetime.now()
        })

    generate_report(report_data, REPORT_FILE)

    print("Reminder automation completed.")



if __name__ == "__main__":

    setup_logging()

    print("Email Automation & Reminder System Started")

    start_scheduler(process_reminders)