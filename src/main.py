import pandas as pd
import smtplib
from email.message import EmailMessage

# -----------------------
# CONFIG
# -----------------------
SENDER_EMAIL = "aarthikole18@gmail.com"
SENDER_PASSWORD = "mdsyrsnexjgaofuw"
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587

CONTACT_FILE = "data/contacts.csv"


# -----------------------
# SEND SINGLE EMAIL
# -----------------------
def send_email(receiver_email, subject, message):
    try:
        msg = EmailMessage()
        msg["From"] = SENDER_EMAIL
        msg["To"] = receiver_email
        msg["Subject"] = subject
        msg.set_content(message)

        server = smtplib.SMTP(SMTP_SERVER, SMTP_PORT)
        server.starttls()
        server.login(SENDER_EMAIL, SENDER_PASSWORD)
        server.send_message(msg)
        server.quit()

        print(f"✅ Sent to {receiver_email}")
        return True

    except Exception as e:
        print(f"❌ Failed for {receiver_email}: {e}")
        return False


# -----------------------
# BULK EMAIL SYSTEM
# -----------------------
def send_bulk_email(subject, message):
    df = pd.read_csv(CONTACT_FILE)

    success = 0
    failed = 0

    for index, row in df.iterrows():
        result = send_email(row["email"], subject, message)

        if result:
            success += 1
        else:
            failed += 1

    print("\n📊 FINAL REPORT")
    print(f"Total: {len(df)}")
    print(f"Success: {success}")
    print(f"Failed: {failed}")


# -----------------------
# TEST RUN
# -----------------------
if __name__ == "__main__":
    send_bulk_email(
        subject="Automation Test Email",
        message="Hello! This is a bulk email system test."
    )