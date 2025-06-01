import os
import time
import glob
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

from utils.searcher import get_pkgs_list
from modules.logger import Logger
from modules.fs import FileSystem
from utils.var import *


fs = FileSystem()
logger = Logger(log_file='receiver.log')

class Receiver():
    """Класс для получения входящих сообщений из директорий обмена
    """
    def __init__(self, search_dir: str, path_to_tmp_dir: str):
        """Функция инициализации класса

        Args:
            search_dir (str): Директория поиска входящих пакетов
            path_to_tmp_dir (str): Временна директория для обработки входящих пакетов
        """
        self.search_dir = search_dir # Директория поиска входящих пакетов
        self.path_to_tmp_dir = path_to_tmp_dir # Временна директория для обработки входящих пакетов
        
        # Запускаем функцию приема пакетов при инициализации класса
        self.receive()
    
    def __get_valid_pkgs_list(self):
        """Функция получения списка валидных пакетов определенной порции\n
           Значение кол-ва пакетов в порции задается в файле конфигурации
        """ 
        def check_valid_pkg(path_to_pkg):
            """Функция для проверки валидности пакета

            Args:
                path_to_pkg (str): Путь до пакета

            Returns:
                bool: True или False
            """
            pkg_name = os.path.basename(path_to_pkg)
            # Проверяем есть ли пакет в бэкапе, еси да то удаляем его
            if os.path.exists(os.path.join(BACKUP_IN, pkg_name)) or os.path.exists(os.path.join(BACKUP_OUT, pkg_name)):
                fs.rm(path_to_pkg)
                return False
            
            # Проверяем что пакет не является файлом
            if os.path.isfile(path_to_pkg):
                return False
            
            # Проверяем что пакет не пустой
            if not os.listdir(path_to_pkg):
                return False
            
            # Проверяем что в пакете нет папок
            if any(os.path.isdir(os.path.join(path_to_pkg, file)) for file in os.listdir(path_to_pkg)):
                return False
            
            # Проверяем что пакет старше временной метки
            # Временная метка задается в файле конфигурации
            time_dif = time.time() - os.path.getmtime(path_to_pkg)
            if time_dif < TIME_STAMP:
                return False
            
            # Проверяем что пакет содержит служебный файл .ini или .ltr
            if not any(glob.glob(os.path.join(path_to_pkg, ext)) for ext in ['*.ini', '*.ltr']):
                return False
            
            # Возвращаем True если все проверки пройдены
            return True

        valid_pkgs_list = []
        
        counter = 0
        max_chunk = 150
        
        paths_to_pkgs_list = get_pkgs_list(self.search_dir)
        if not paths_to_pkgs_list:
            return valid_pkgs_list
            
        logger.print_info_log('Список найденных сообщений в директории {} {}'.format(self.search_dir, paths_to_pkgs_list))
        
        for path_to_pkg in paths_to_pkgs_list:
            if check_valid_pkg(path_to_pkg) is True and counter <= max_chunk:
                counter += 1
                valid_pkgs_list.append(path_to_pkg)
                
        logger.print_info_log('Список валидных сообщений в директории {} {}'.format(self.search_dir, paths_to_pkgs_list))
        return valid_pkgs_list
                

    def receive(self):
        """Функция получения валидных пакетов
        """
        # Получаем кол-во ядер процессора для регулировки кол-ва создаваемых потоков
        cpu_count = os.cpu_count() or 1  # Получаем количество доступных CPU
        max_workers = cpu_count * THREAD_MULTIPLIER  # Увеличиваем количество потоков для I/O-bound задач
        
        # Получаем порцию валидных пакетов
        valid_pkgs_list = self.__get_valid_pkgs_list()
        
        # Проверяем на пустоту списка
        if len(valid_pkgs_list) == 0:
            return
        
        # Запускаем потоки для копирования валидных пакетов во временную директория для обработки
        with ThreadPoolExecutor(max_workers=max_workers) as executor:
            for path_to_pkg in valid_pkgs_list:
                logger.print_info_log('Сообщение {} получено'.format(os.path.basename(path_to_pkg)))
                executor.submit(fs.mv, path_to_pkg, self.path_to_tmp_dir)


def start():  
    # Создаем структуру состоящую из директории поиска и временной директории для обработки для каждого направления движения пакетов.
    paths = {
        MEDO_IN : TMP_MEDO,
        SED_OUT : TMP_SED,
        DSP_OUT : TMP_DSP
    }
    
    # Запускаем процесс отдельный процесс для каждого направления
    with ProcessPoolExecutor() as executor:
        for key, value in paths.items():
            executor.submit(Receiver, key, value)