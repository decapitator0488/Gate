import os
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

from utils.var import TMP_MEDO, TMP_SED, TMP_DSP, BACKUP_IN, BACKUP_OUT
from modules.fs import FileSystem
from modules.config import Logger
from utils.searcher import get_pkgs_list
from handlers.content import ContentChecker
from handlers.zip import ZipChecker


fs = FileSystem()
logger = Logger(log_file='processing.log')

class Processing:
    def __init__(self, path_tmp_dir: str, backup_dir: str):
        self.path_tpm_dir = path_tmp_dir
        self.backup_dir = backup_dir
        self.run_processing()

    def backup_pkg(self, path_to_pkg):
        if fs.cp(path_to_pkg, self.backup_dir) is True:
            logger.print_info_log('Резервная копия сообщения {} создана'.format(os.path.basename(path_to_pkg)))
        else:
            logger.print_error_log('Ошибка создания резервной копии сообщения {}'.format(os.path.basename(path_to_pkg)))
    
    def check_content(self, path_to_pkg):
        cc = ContentChecker(path_to_pkg)
        result = cc.check()
        return result
    
    
    def check_zip(self, path_to_pkg: str):
        zc = ZipChecker()
        result = zc.check(path_to_pkg)
        return result
    
    def check_white_list(self, path_to_pkg: str):
        pass
    
    def get_pkg_data(self, path_to_pkg: str):
        pass
    
    def merge_all_handlers(self, path_to_pkg: str):
        self.backup_pkg(path_to_pkg)
        self.check_content(path_to_pkg)
        self.check_zip(path_to_pkg)
        self.check_white_list(path_to_pkg)
        self.get_pkg_data(path_to_pkg)
    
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