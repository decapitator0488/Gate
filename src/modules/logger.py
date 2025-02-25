import os
import logging
import inspect

class Logger():
    head_logger = logging.getLogger()
    
    def __init__(self, log_file='general.log'):
        """Инициализация класса логирования"""
        # Создание файла для лога
        dir_log = os.path.join('/var', 'log', 'GateApp')
        path_to_log_file = os.path.join(dir_log, log_file)
        
        try:
            os.makedirs(dir_log, exist_ok=True)
            open(path_to_log_file, 'a+')
        except Exception as e:
            print(f"Ошибка создания файла журналирования: {e}".format(e))
            exit()
                    
        logging.basicConfig(
            filename=path_to_log_file,
            level=logging.DEBUG,
            format='%(asctime)s - [%(levelname)s] - %(message)s'
        )
        self.head_logger = logging.getLogger()
    
    def print_debug_log(self, message):
        """Записывает отладочное сообщение в лог с указанием функции и номера строки, из которой был вызван метод."""
        # Получаем информацию о вызывающем контексте
        caller_frame = inspect.currentframe().f_back
        caller_function = caller_frame.f_code.co_name  # Имя вызывающей функции
        caller_line_number = caller_frame.f_lineno     # Номер строки вызова
        caller_file_name = caller_frame.f_code.co_filename  # Имя файла вызова
        # Записываем сообщение в лог с дополнительной информацией
        self.head_logger.debug(f"{message} (функция: {caller_function}, строка: {caller_line_number}, файл: {caller_file_name})")

    def print_info_log(self, message):
        """Записывает информационное сообщение в лог."""
        self.head_logger.info(message)

    def print_warning_log(self, message):
        """Записывает предупреждающее сообщение в лог."""
        self.head_logger.warning(message)

    def print_error_log(self, message):
        """Записывает сообщение об ошибке в лог."""
        self.head_logger.error(message)

    def print_critical_log(self, message):
        """Записывает критическое сообщение в лог."""
        self.head_logger.critical(message)