# Email Automation & Reminder System

## Overview

Email Automation & Reminder System is a Python-based project that automates reminder emails using CSV datasets, SMTP integration, scheduling, and a Streamlit dashboard.

The system helps automate repetitive communication tasks like:
- meeting reminders
- training notifications
- follow-up emails
- admin alerts

It also generates logs and reports for monitoring email activity.

---

# Features

- Automated email reminders
- Personalized email templates
- CSV-based contact management
- SMTP email integration
- Reminder scheduling
- Dry-run testing mode
- Logging and report generation
- Streamlit dashboard

---

# Tech Stack

- Python
- Pandas
- Streamlit
- SMTP
- schedule
- dotenv

---

# Project Structure


Email-Automation-Reminder-System/
│
├── data/
├── templates/
├── src/
├── outputs/
├── logs/
├── images/
|
│
├── dashboard.py
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
└── .env.example


---

# Installation

## Create Virtual Environment

### Windows


python -m venv venv
venv\Scripts\activate

### Mac/Linux


python3 -m venv venv
source venv/bin/activate


---

# Install Dependencies


pip install -r requirements.txt

---

# Environment Variables

Create `.env` file:

EMAIL_ADDRESS=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
DRY_RUN=True


---

# Run Project

## Run Automation System

python main.py


## Run Dashboard


streamlit run dashboard.py


---

# Dashboard Features

- Overview Section
- Contacts Viewer
- Reminder Viewer
- Reports Section
- Logs Monitoring

---

# Sample Output

Email Automation & Reminder System Started
Scheduler started...
[DRY RUN] Email simulated for: john@example.com

---

# Learning Outcomes

- Python automation
- SMTP email workflows
- Task scheduling
- Dashboard development
- Logging and reporting
- CSV processing

---

# Future Improvements

- FastAPI integration
- Database support
- Authentication system
- Email analytics dashboard

---