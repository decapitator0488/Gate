import os
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from utils.var import *

from modules.logger import Logger


logger = Logger()

class Email:
    def __init__(self):
        pass
    
    def _get_email_cred(self):
        """Функция получения данных авторизации к электронной почте

        Returns:
            str: Адрес почты
            str: Пароль
        """
        if os.path.exists(PATH_TO_CRED):
            with open(PATH_TO_CRED, "r") as creds_file:
                for creds_file_content in creds_file:
                    creds_file_content = creds_file_content.strip()
                    if creds_file_content.find("gate_email")  != -1:
                        delimiter_position = creds_file_content.rfind("=")
                        gate_email = creds_file_content[delimiter_position + 1:]
                    if creds_file_content.find("gate_pass")  != -1:
                        delimiter_position = creds_file_content.rfind("=")
                        gate_pass = creds_file_content[delimiter_position + 1:]
            return gate_email, gate_pass
        else:
            logger.print_error_log("Файл с данными авторизации для электронной почты не найден")
        
        
        
    def send_email(self, subject: str, msg: str):
        """Функция отправки оповещений на электронную почту

        Args:
            subject (str): Тема письма
            msg (str): Текст письма
        """
        if USE_SSL is True:
            try:
                smtp_obj = smtplib.SMTP_SSL(IP_SMTP_SERVER, PORT_SMTP_SERVER, None, 20.0, None)
                logger.print_debug_log("Подключение к SMTP_SSL серверу")
            except Exception as e:
                logger.print_error_log("Ошибка подключение к SMTP_SSL серверу [{}]".format(e))
            
            gate_email, gate_pass = self._get_email_cred()
            
            try:
                smtp_obj.login(gate_email, gate_pass)
            except Exception as e:
                logger.print_error_log("Ошибка авторизации к технологической учетной записи ПО Шлюз МЭДО [{}]".format(e))
        else:
            try:
                smtp_obj = smtplib.SMTP(IP_SMTP_SERVER, PORT_SMTP_SERVER, None, 20.0, None)
                logger.print_debug_log("Подключение к SMTP серверу")
            except Exception as e:
                logger.print_error_log("Ошибка подключение к SMTP серверу [{}]".format(e))
                
            if USE_TLS is True:
                smtp_obj.starttls()
                
                gate_email, gate_pass = self._get_email_cred()
                
                try:
                    smtp_obj.login(gate_email, gate_pass)
                except Exception as e:
                    logger.print_error_log("Ошибка авторизации к технологической учетной записи ПО Шлюз МЭДО [{}]".format(e))
            else:
                gate_email = GATE_EMAIL_NAME
            
            latter = MIMEMultipart()
            latter["Subject"] = subject
            latter["From"] = gate_email
            latter["To"] = RECIPIENTS_EMAIL
            latter.attach(MIMEText(msg, "plain"))
            smtp_obj.sendmail(latter["From"], latter["To"], latter.as_string())

            smtp_obj.quit()  