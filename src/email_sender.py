import os
import smtplib
import logging
from email.message import EmailMessage
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

EMAIL_ADDRESS = os.getenv("EMAIL_ADDRESS")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
DRY_RUN = os.getenv("DRY_RUN", "True") == "True"



def send_email(to_email, subject, body):
    """
    Send email using SMTP.
    """

    try:

        if DRY_RUN:
            print(f"[DRY RUN] Email simulated for: {to_email}")
            logging.info(f"DRY RUN email simulated for {to_email}")
            return "SUCCESS"

        msg = EmailMessage()
        msg["Subject"] = subject
        msg["From"] = EMAIL_ADDRESS
        msg["To"] = to_email
        msg.set_content(body)

        with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
            smtp.starttls()
            smtp.login(EMAIL_ADDRESS, EMAIL_PASSWORD)
            smtp.send_message(msg)

        print(f"Email sent to {to_email}")
        logging.info(f"Email sent to {to_email}")

        return "SUCCESS"

    except Exception as error:

        print(f"Failed to send email to {to_email}")
        logging.error(f"Failed to send email to {to_email}: {error}")

        return "FAILED"