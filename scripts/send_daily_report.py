# scripts/send_daily_report.py
import smtplib
from email.mime.text import MIMEText
from scripts.db_helper import get_attendance_by_date
from datetime import datetime

def build_report(date_str=None):
    rows = get_attendance_by_date(date_str)
    if not rows:
        return "No attendance recorded."
    body = "Attendance report for " + (date_str or datetime.now().strftime('%Y-%m-%d')) + "\n\n"
    for name, roll, time in rows:
        body += f"{time}\t{name}\t{roll or ''}\n"
    return body

def send_email(smtp_host, smtp_port, sender, password, recipients, subject, body):
    msg = MIMEText(body)
    msg["From"] = sender
    msg["To"] = ", ".join(recipients)
    msg["Subject"] = subject
    server = smtplib.SMTP(smtp_host, smtp_port)
    server.starttls()
    server.login(sender, password)
    server.sendmail(sender, recipients, msg.as_string())
    server.quit()

if __name__ == "__main__":
    # configure
    smtp_host = "smtp.gmail.com"
    smtp_port = 587
    sender = "youremail@gmail.com"
    password = "your_app_password"  # use App Passwords for Gmail
    recipients = ["teacher@example.com"]
    subject = "Daily Attendance Report"
    body = build_report()
    send_email(smtp_host, smtp_port, sender, password, recipients, subject, body)
    print("Email sent.")
