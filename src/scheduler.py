import schedule
import time
from src.main import send_email

# -----------------------
# SAMPLE REMINDER TASK
# -----------------------
def send_reminder():
    print("📩 Sending scheduled reminder email...")

    send_email(
        receiver_email="your_receiver@gmail.com",
        subject="⏰ Reminder: Task Due",
        message="This is your scheduled reminder from automation system."
    )

    print("✅ Reminder sent successfully")


# -----------------------
# SCHEDULE JOBS
# -----------------------

# Every 1 minute (for testing)
schedule.every(1).minutes.do(send_reminder)

# -----------------------
# RUN LOOP
# -----------------------
print("🚀 Scheduler running... Press CTRL+C to stop")

while True:
    schedule.run_pending()
    time.sleep(1)