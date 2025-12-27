import os
import smtplib
from email.message import EmailMessage
from pathlib import Path
from dotenv import load_dotenv

# LOAD .env
env_path = Path(__file__).parent / ".env"
load_dotenv(dotenv_path=env_path)

# SMTP CONFIG
host = os.getenv("SMTP78_HOST")
port = int(os.getenv("SMTP78_PORT", "587"))
user = os.getenv("SMTP78_USER")
pwd  = os.getenv("SMTP78_PASS")

sender_name  = os.getenv("SENDER_NAME", "MariBank Support Team")
sender_email = os.getenv("SENDER_EMAIL") or user

# ✅ MULTIPLE RECEIVERS (FIXED: may comma!)
receivers = [
    "sidnapoles5@gmail.com",
    "laylolachico@gmail.com",
]

# EMAIL
msg = EmailMessage()
msg["From"] = f"{sender_name} <{sender_email}>"

# ✅ Best practice: ikaw ang To, sila naka Bcc (di nila makikita isa’t isa)
msg["To"] = sender_email
msg["Bcc"] = ", ".join(receivers)

msg["Subject"] = "MariBank Support Team"
msg.set_content(
"""Dear Valued Customer,

A purchase transaction has been successfully processed on your MariBank account.

Amount: ₱3,282.28
Status: Successful
Date & Time: 12/28/2025

If you do not recognize this transaction, please contact MariBank Customer Support immediately.

Sincerely,
MariBank Customer Support Team

This is an automated message. Please do not reply.
"""
)

# DEBUG
print("SMTP HOST:", host)
print("SMTP PORT:", port)
print("SMTP USER:", user)
print("PASSWORD LENGTH:", len(pwd or ""))
print("TO:", msg["To"])
print("BCC:", msg["Bcc"])

# SEND
try:
    with smtplib.SMTP(host, port) as server:
        server.ehlo()
        server.starttls()
        server.ehlo()
        server.login(user, pwd)
        server.send_message(msg)

    print("✅ EMAIL SENT SUCCESSFULLY")

except Exception as e:
    print("❌ EMAIL FAILED")
    print(e)
