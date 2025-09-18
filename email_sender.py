import smtplib
import ssl
import logging

def send_notification_email(config, subject, message):
    """Sends an email notification using the settings from the config file."""
    try:
        sender_email = config.get('EMAIL', 'SENDER_EMAIL')
        sender_password = config.get('EMAIL', 'SENDER_PASSWORD')
        receiver_email = config.get('EMAIL', 'RECEIVER_EMAIL')
        smtp_server = config.get('EMAIL', 'SMTP_SERVER')
        smtp_port = config.getint('EMAIL', 'SMTP_PORT')

        context = ssl.create_default_context()
        with smtplib.SMTP_SSL(smtp_server, smtp_port, context=context) as server:
            server.login(sender_email, sender_password)
            email_message = f"Subject: {subject}\n\n{message}"
            server.sendmail(sender_email, receiver_email, email_message)
            logging.info(f"Successfully sent email with subject: '{subject}'")

    except smtplib.SMTPAuthenticationError as e:
        logging.error(f"Authentication failed: {e}. Check SENDER_PASSWORD in config.ini.")

    except Exception as e:
        logging.error(f"Failed to send email. Error: {e}")