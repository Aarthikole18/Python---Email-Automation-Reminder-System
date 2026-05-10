import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

SENDER_EMAIL = "aarthikole18@gmail.com"
SENDER_PASSWORD = "mdsyrsnexjgaofuw"

def send_email(receiver_email, subject, message_body):
    try:
        print("Connecting SMTP...")

        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()

        print("Logging in...")

        server.login(SENDER_EMAIL, SENDER_PASSWORD)

        print("Sending email...")

        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver_email
        msg["Subject"] = subject

        msg.attach(MIMEText(message_body, "plain"))

        server.send_message(msg)
        server.quit()

        print("✅ EMAIL SENT SUCCESSFULLY")
        return True

    except Exception as e:
        print("❌ REAL ERROR:", str(e))   # IMPORTANT
        return False