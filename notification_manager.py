# ==========================================
# MODULE: Notification Manager
# BUSINESS GOAL: Handles all outbound email alerts for game deals.
#                Credentials are loaded securely from a .env file.
# REQUIREMENTS: python-dotenv, smtplib (built-in)
# ==========================================

# =====================
# IMPORTS
# =====================
from dotenv import load_dotenv
from smtplib import SMTP, SMTPAuthenticationError, SMTPConnectError
import os

load_dotenv()


class NotificationManager:

    # =====================
    # CONSTRUCTOR
    # Loads email credentials securely from environment variables.
    # Never hardcode credentials always use a .env file.
    # =====================
    def __init__(self):
        self._smtp_host = "smtp.gmail.com"
        self._smtp_port = 587
        self._sender_email = os.getenv("SENDER_EMAIL")
        self._password = os.getenv("PASSWORD")
        self._receiver_email = os.getenv("RECEIVER_EMAIL")

    # =====================
    # SEND EMAIL
    # Connects to Gmail via TLS, logs in, and sends the deal alert.
    # Returns True on success, False on any failure caller decides next step.
    # =====================
    def send_email(self, message):
        formatted_message = f"Subject: 🎮 Game Deal Alert!\n\n{message}"

        try:
            with SMTP(self._smtp_host, self._smtp_port) as connection:
                # Safeguard: Upgrades connection to encrypted TLS before sending credentials
                connection.starttls()
                connection.login(user=self._sender_email, password=self._password)
                connection.sendmail(
                    from_addr=self._sender_email,
                    to_addrs=self._receiver_email,
                    msg=formatted_message.encode("utf-8")
                )
            return True

        except SMTPAuthenticationError:
            # Gmail rejected the login  usually wrong credentials or app password not set
            print("❌ Email login failed. Check SENDER_EMAIL and PASSWORD in your .env file.")
            return False

        except SMTPConnectError:
            # Could not reach Gmail's server network issue or port blocked
            print("❌ Could not connect to the mail server. Check your internet connection.")
            return False