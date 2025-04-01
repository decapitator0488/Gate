import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

from modules.fs import FileSystem
from modules.config import Logger

from utils.var import *
from utils.searcher import get_pkgs_list
from utils.checkpoints import CheckPoints

from handlers.content import ContentChecker
from handlers.zip import ZipChecker
from handlers.extension import ExtensionChecker
from handlers.parser import XmlDataParser


fs = FileSystem()
logger = Logger(log_file='processing.log')

class Processing:
    def __init__(self, path_tmp_dir: str, backup_dir: str):
        self.path_tpm_dir = path_tmp_dir
        self.backup_dir = backup_dir
        self.run_processing() 
    
    def execute_handlers(self, path_to_pkg: str) -> None:
        """Метод для запуска проверок полученного пакета

        Args:
            path_to_pkg (str): Путь до пакета
        """        
        check_points = CheckPoints(path_to_pkg)
        
        # Записываем время получения пакета
        if check_points.get_value('AcceptTime') is None:
            current_time = datetime.now()
            formatted_time = current_time.strftime("%H:%M:%S")
            check_points.set_value('AcceptTime', formatted_time)
        
        # Создаем резервную копию пакета
        if check_points.get_value('Backup') is None:
            if fs.cp(path_to_pkg, self.backup_dir) is True:
                logger.print_info_log('Резервная копия сообщения {} создана'.format(os.path.basename(path_to_pkg)))
                check_points.set_value('Backup', True)
            else:
                logger.print_error_log('Ошибка создания резервной копии сообщения {}'.format(os.path.basename(path_to_pkg)))
                check_points.set_value('Backup', False)
           
        # Проверяем на консистентность
        if USE_CONTENT_FILTER is True and check_points.get_value('Content') is None:
            cc = ContentChecker(path_to_pkg)
            result_content = cc.check()
            
            if result_content is True:
                logger.print_info_log('Проверка заявленных файлов в сообщении {} выполнена'.format(os.path.basename(path_to_pkg)))
                check_points.set_value('Content', True)
            else:
                logger.print_error_log('Проверка заявленных файлов в сообщении {} не выполнена'.format(os.path.basename(path_to_pkg)))
                check_points.set_value('Content', False)
        
        # Распаковываем архив в сообщении если он есть
        if check_points.get_value('Zip') is None:
            zc = ZipChecker(path_to_pkg)
            result_zip = zc.check()
            
            if result_zip is True:
                logger.print_info_log('Проверка архивов в сообщении {} выполнена'.format(os.path.basename(path_to_pkg)))
                check_points.set_value('Zip', True)
            elif result_zip is None:
                logger.print_info_log('В сообщении {} нет архива'.format(os.path.basename(path_to_pkg)))
            else:
                logger.print_error_log('Проверка архивов в сообщении {} не выполнена'.format(os.path.basename(path_to_pkg)))
                check_points.set_value('Zip', False)
        
        # Проверяем на белый список расширений
        if USE_WHITE_LIST_FILTER is True and check_points.get_value('WhiteList') is None:
            ec = ExtensionChecker(path_to_pkg)
            result_extension = ec.check()
            
            if result_extension is True:
                logger.print_info_log('Проверка белого списка расширений в сообщении {} выполнена'.format(os.path.basename(path_to_pkg)))
                check_points.set_value('WhiteList', True)
            else:
                logger.print_info_log('Проверка белого списка расширений в сообщении {} не выполнена'.format(os.path.basename(path_to_pkg)))
                check_points.set_value('WhiteList', False)
        
        check_points.save_info_file()
        logger.print_info_log('Проверка сообщения {} выполнена'.format(os.path.basename(path_to_pkg)))
        
        # Запускаем парсинг
        parser = XmlDataParser(path_to_pkg)
        parser.start()
        
        
    
    def run_processing(self):
        paths_to_pkgs_list = get_pkgs_list(self.path_tpm_dir)
        if len(paths_to_pkgs_list) == 0:
            return
        
        # Получаем кол-во ядер процессора для регулировки кол-ва создаваемых потоков
        cpu_count = os.cpu_count() or 1  # Получаем количество доступных CPU
        max_workers = cpu_count * 3  # Увеличиваем количество потоков для I/O-bound задач
        
        # Запускаем потоки для копирования валидных пакетов во временную директория для обработки
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            for path_to_pkg in paths_to_pkgs_list:
                try:
                    executor.submit(self.execute_handlers, path_to_pkg)
                except Exception as e:
                    print(f'Ошибка обработки пакета {os.path.basename(path_to_pkg)}, : {e}')

def start():
    start_params = {
        TMP_MEDO : BACKUP_IN,
        TMP_SED : BACKUP_OUT,
        TMP_DSP : BACKUP_OUT
    }
    
    # Запускаем процесс отдельный процесс для каждого направления
    with ProcessPoolExecutor() as executor:
        for key, value in start_params.items():
            executor.submit(Processing, key, value)