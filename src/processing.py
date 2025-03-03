import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

from modules.fs import FileSystem
from modules.config import Logger

from utils.var import *
from utils.searcher import get_pkgs_list
from utils.checkpoints import init_info_file, update_value, get_value

from handlers.content import ContentChecker
from handlers.zip import ZipChecker
from handlers.extension import ExtensionChecker


fs = FileSystem()
logger = Logger(log_file='processing.log')

class Processing:
    def __init__(self, path_tmp_dir: str, backup_dir: str):
        self.path_tpm_dir = path_tmp_dir
        self.backup_dir = backup_dir
        self.run_processing() 
    
    def check_zip(self, path_to_pkg: str):
        zc = ZipChecker()
        result = zc.check(path_to_pkg)
        return result
    
    def execute_handlers(self, path_to_pkg: str) -> None:
        """Метод для запуска проверок полученного пакета

        Args:
            path_to_pkg (str): Путь до пакета
        """
        pkg_name = os.path.basename(path_to_pkg)
        
        # Создаем информационный файл для контейнера
        init_info_file(pkg_name)
        
        # Записываем время получения пакета
        if get_value('AcceptTime', pkg_name) is None:
            current_time = datetime.now()
            formatted_time = current_time.strftime("%H:%M:%S")
            update_value('AcceptTime', formatted_time, pkg_name)
        
        # Создаем резервную копию пакета
        if get_value('Backup', pkg_name) is None:
            if fs.cp(path_to_pkg, self.backup_dir) is True:
                logger.print_info_log('Резервная копия сообщения {} создана'.format(os.path.basename(path_to_pkg)))
                update_value('Backup', True, path_to_pkg)
            else:
                logger.print_error_log('Ошибка создания резервной копии сообщения {}'.format(os.path.basename(path_to_pkg)))
                update_value('Backup', False, path_to_pkg)
                
        # Проверяем на консистентность
        if USE_CONTENT_FILTER is True and get_value('Content', pkg_name) is None:
            cc = ContentChecker(path_to_pkg)
            result_content = cc.check()
            
            if result_content is True:
                logger.print_info_log('Проверка заявленных файлов в сообщении {} выполнена'.format(os.path.basename(path_to_pkg)))
                update_value('Content', True, path_to_pkg)
            else:
                logger.print_error_log('Проверка заявленных файлов в сообщении {} не выполнена'.format(os.path.basename(path_to_pkg)))
                update_value('Content', False, path_to_pkg)
                fs.mv(path_to_pkg, BLOCKED_CONTENT)
                return
        
        # Распаковываем архив в сообщении если он есть
        if get_value('Zip', pkg_name) is None:
            zc = ZipChecker(path_to_pkg)
            result_zip = zc.check()
            
            if result_zip is True:
                logger.print_info_log('Проверка архивов в сообщении {} выполнена'.format(os.path.basename(path_to_pkg)))
                update_value('Zip', True, path_to_pkg)
            else:
                logger.print_error_log('Проверка архивов в сообщении {} не выполнена'.format(os.path.basename(path_to_pkg)))
                update_value('Zip', False, path_to_pkg)
                fs.mv(path_to_pkg, BLOCKED_ZIP)
                return
        
        # Проверяем на белый список расширений
        if USE_WHITE_LIST_FILTER is True and get_value('WhiteList', pkg_name) is None:
            ec = ExtensionChecker(path_to_pkg)
            result_extension = ec.check()
            
            if result_extension is True:
                logger.print_info_log('Проверка белого списка расширений в сообщении {} выполнена'.format(os.path.basename(path_to_pkg)))
                update_value('WhiteList', True, path_to_pkg)
            else:
                logger.print_info_log('Проверка белого списка расширений в сообщении {} не выполнена'.format(os.path.basename(path_to_pkg)))
                update_value('WhiteList', False, path_to_pkg)
                fs.mv(path_to_pkg, BLOCKED_WHITE_LIST)
                return
        
        
        
        
        
        logger.print_info_log('Все проверки для сообщения {} выполнены'.format(os.path.basename(path_to_pkg)))
    
    def run_processing(self):
        paths_to_pkgs_list = get_pkgs_list(self.path_tpm_dir)
        if len(paths_to_pkgs_list) == 0:
            return
        
        # Получаем кол-во ядер процессора для регулировки кол-ва создаваемых потоков
        cpu_count = os.cpu_count() or 1  # Получаем количество доступных CPU
        max_workers = cpu_count * 8  # Увеличиваем количество потоков для I/O-bound задач
        
        # Запускаем потоки для копирования валидных пакетов во временную директория для обработки
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            for path_to_pkg in paths_to_pkgs_list:
                executor.submit(self.merge_all_handlers, path_to_pkg)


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