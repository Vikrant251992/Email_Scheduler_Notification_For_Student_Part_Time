import schedule
import time
from config_setup import setup_config_and_logging
from email_sender import send_notification_email
from schedule_reader import process_schedule

def run_scheduler():
    config = setup_config_and_logging()
    process_schedule(config, send_notification_email)

# Schedule the run_scheduler function to run every hour
schedule.every().hour.do(run_scheduler)
# Initial run to log immediately
run_scheduler()

# Keep the script running to check for scheduled tasks
print("Scheduler started. Press Ctrl+C to stop.")
while True:
    schedule.run_pending()
    time.sleep(10)