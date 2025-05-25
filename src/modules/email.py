import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from utils.var import SEND_EMAIL_RESPONSE

from modules.logger import Logger


class Email:
    def __init__(self):
        pass
    
    def _get_email_cred(self):
        pass
    
    def send_email(self, subject: str, msg_body: str):
        pass