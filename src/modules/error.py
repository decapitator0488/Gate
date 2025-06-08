import os

from utils.var import *

from modules.logger import Logger
from modules.fs import FileSystem
from modules.checkpoints import CheckPoints
from modules.email import Email

from template import email_template


logger = Logger(log_file='router.log')
fs = FileSystem()
email = Email()

class ErrorHandlers:
    def __init__(self, path_to_pkg: str, check_points: CheckPoints):
        self.check_points = check_points
        
        
        self.path_to_pkg = path_to_pkg
        self.pkg_name = os.path.basename(path_to_pkg) # Имя пакета
        self.pkg_dir = os.path.dirname(path_to_pkg) # Директория в который находится пакет
        
        self.path_to_info_file = os.path.join(CREATE_INFO_FILES, self.pkg_name + '.json') # Путь до информационного файла с информацией о передаваемом пакете
        
        self.content_filter_status = self.check_points.get_value('Content')
        self.zip_filter_status = self.check_points.get_value('Zip')
        self.white_list_filter_status = self.check_points.get_value('WhiteList')
        self.dsp_status = self.check_points.get_value('Dsp')
    
    def _update_info_file(self):
        self.check_points.set_value('Send', False)
        self.check_points.save_info_file()
    
    def _get_info_file_dir(self):
        if self.pkg_dir == TMP_MEDO:
            if self.dsp_status is True:
                return DSP_INFO_FILES_IN
            else:
                return SED_INFO_FILES_IN
        elif self.pkg_dir == TMP_SED:
            return SED_INFO_FILES_OUT
        elif self.pkg_dir == TMP_DSP:
            return DSP_INFO_FILES_OUT
    
    def _check_content_filter_status(self):
        if USE_CONTENT_FILTER is True and self.content_filter_status is False:           
            if fs.cp(os.path.join(BACKUP_IN, self.pkg_name), BLOCKED_CONTENT):
                logger.print_error_log('Сообщение {} заблокировано на сервере Шлюз. Причина - Content Error'.format(self.pkg_name))
                
                self._update_info_file()
            
                if SEND_INFO_FILES is True:
                    if fs.cp(self.path_to_info_file, self._get_info_file_dir()):
                        logger.print_info_log('Информационное сообщение для сообщения {} отправлено'.format(self.pkg_name))
                if SEND_EMAIL_RESPONSE is True:
                    subject, msg = email_template.content_error(self.pkg_name)
                    email.send_email(subject, msg)
            return False
        return True
    
    def _check_zip_filter_status(self):
        if self.zip_filter_status is False:
            if fs.cp(os.path.join(BACKUP_IN, self.pkg_name), BLOCKED_ZIP):
                logger.print_error_log('Сообщение {} заблокировано на сервере Шлюз. Причина - Zip Error'.format(self.pkg_name))
                
                self._update_info_file()
            
                if SEND_INFO_FILES is True:
                    if fs.cp(self.path_to_info_file, self._get_info_file_dir()):
                        logger.print_info_log('Информационное сообщение для сообщения {} отправлено'.format(self.pkg_name))
                if SEND_EMAIL_RESPONSE is True:
                    subject, msg = email_template.zip_error(self.pkg_name)
                    email.send_email(subject, msg)
            return False
        return True
    
    def _check_white_list_filter_status(self):
        if USE_WHITE_LIST_FILTER is True and self.white_list_filter_status is False:
            logger.print_error_log('Сообщение {} заблокировано на сервере Шлюз. Причина - WhiteList Error'.format(self.pkg_name))
            if fs.cp(os.path.join(BACKUP_IN, self.pkg_name), BLOCKED_WHITE_LIST):
                
                self._update_info_file()
            
                if SEND_INFO_FILES is True:
                    if fs.cp(self.path_to_info_file, self._get_info_file_dir()):
                        logger.print_info_log('Информационное сообщение для сообщения {} отправлено'.format(self.pkg_name))
                if SEND_EMAIL_RESPONSE is True:
                    subject, msg = email_template.white_list_error(self.pkg_name)
                    email.send_email(subject, msg)
            return False
        return True
    
    def check_errors(self):
        print('Проверяем ошибки в процессе обработки ТК')
        
        content_filter_status_result = self._check_content_filter_status()
        zip_filter_status_result = self._check_zip_filter_status()
        white_list_filter_status_result = self._check_white_list_filter_status()
        
        if (content_filter_status_result is False or
            zip_filter_status_result is False or
            white_list_filter_status_result is False):

            fs.rm(self.path_to_pkg)
            fs.cp(self.path_to_info_file, BACKUP_INFO_FILES)
            fs.rm(self.path_to_info_file)
            return False
        return True