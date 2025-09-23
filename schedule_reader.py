from datetime import datetime, timedelta, time
import openpyxl
import logging


def process_schedule(config, send_notification_email):
    try:
        workbook = openpyxl.load_workbook('schedule.xlsx')
        sheet = workbook.active
        logging.info("Successfully loaded schedule.xlsx.")

        current_datetime = datetime.now()
        current_weekday = current_datetime.strftime('%A')
        found_shift_today = False

        # Check if it's 11:00 AM IST to send the daily notification
        logging.info(f"Current datetime (raw): {current_datetime}")
        if current_datetime.hour == 13: and current_datetime.minute == 0:
            logging.info("Entered 15 PM notification block")
            for row in sheet.iter_rows(min_row=2, values_only=True):
                weekday, hours, shift_start_str = row
                if not weekday:
                    continue
                if weekday.lower() == current_weekday.lower() and hours != 0:
                    found_shift_today = True
                    try:
                        if isinstance(shift_start_str, time):
                            shift_start_str = shift_start_str.strftime('%H:%M')
                            logging.info(f"Converted time object to string: {shift_start_str}")
                        shift_start_time = datetime.strptime(shift_start_str, '%H:%M').time()
                    except ValueError as ve:
                        logging.error(
                            f"Invalid time format for {weekday}: {shift_start_str}. Expected 'HH:MM'. Error: {ve}")
                        continue
                    subject = f"Part-time Job Today: {weekday}!"
                    message = f"Just a heads up, you have a part-time shift today. Hours: {hours}, Start Time: {shift_start_str}."
                    send_notification_email(config, subject, message)

        # Process shifts for reminders and ongoing checks
        for row in sheet.iter_rows(min_row=2, values_only=True):
            weekday, hours, shift_start_str = row
            if not weekday:
                continue
            if weekday.lower() == current_weekday.lower() and hours != 0:
                found_shift_today = True
                try:
                    if isinstance(shift_start_str, time):
                        shift_start_str = shift_start_str.strftime('%H:%M')
                        logging.info(f"Converted time object to string: {shift_start_str}")
                    shift_start_time = datetime.strptime(shift_start_str, '%H:%M').time()
                    shift_start_datetime = datetime.combine(current_datetime.date(), shift_start_time)
                except ValueError as ve:
                    logging.error(
                        f"Invalid time format for {weekday}: {shift_start_str}. Expected 'HH:MM'. Error: {ve}")
                    continue

                one_hour_reminder_time = shift_start_datetime - timedelta(hours=1)
                if current_datetime >= one_hour_reminder_time and current_datetime < shift_start_datetime:
                    reminder_subject = f"1-Hour Reminder: Part-Time Job!"
                    reminder_message = f"Time to head out! Your part-time shift starts in 1 hour at {shift_start_str}."
                    send_notification_email(config, reminder_subject, reminder_message)

        if not found_shift_today:
            logging.info(f"No part-time shifts scheduled for {current_weekday}.")

    except FileNotFoundError:
        logging.error(f"The Excel file 'schedule.xlsx' was not found. Please create it.")
    except Exception as e:
        logging.critical(f"An unexpected error occurred: {e}")