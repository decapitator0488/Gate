import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

from utils.searcher import get_pkgs_list
from utils.checkpoints import CheckPoints
from utils.dsp_uid import insert, select

from modules.logger import Logger
from modules.fs import FileSystem

from utils.var import *


logger = Logger(log_file='Router.log')

class Router():
    def __init__(self, path_to_pkg: str):
        self.path_to_pkg = path_to_pkg
        self.pkg_name = os.path.basename(path_to_pkg)
        self.pkg_dir = os.path.dirname(path_to_pkg)
        
        self.path_to_info_file = os.path.join(CREATE_INFO_FILES, self.pkg_name + '.json')
    
    def send_pkg(self):
        fs = FileSystem()
        check_points = CheckPoints(self.path_to_pkg)
        
        pkg_type = check_points.get_value('Type')
        dsp_status = check_points.get_value('Dsp')
        
        if self.pkg_dir == TMP_MEDO:
            if pkg_type == DOCUMENT or self.pkg_type == CONTAINER:
                if dsp_status is False:
                    fs.mv(self.path_to_pkg, SED_IN)
                    if SEND_INFO_FILES is True:
                        fs.mv(self.path_to_info_file, SED_INFO_FILES_IN)
                
                if dsp_status is True:
                    if OPERATING_MODE == 1:
                        fs.mv(self.path_to_pkg, SED_IN)
                        if SEND_INFO_FILES is True:
                            fs.mv(self.path_to_info_file, SED_INFO_FILES_IN)
                    
                    if OPERATING_MODE == 2:
                        fs.mv(self.path_to_pkg, DSP_IN)
                        if SEND_INFO_FILES is True:
                            fs.mv(self.path_to_info_file, DSP_INFO_FILES_IN)
                        
                        if SENDING_MODE == 1:
                            #ToDo Сделать очистку пакта перед отправкой
                            if SEND_INFO_FILES is True:
                                fs.mv(self.path_to_info_file, SED_INFO_FILES_IN)
                        if SENDING_MODE == 2:
                            pass
                                
            if pkg_type == ACKNOWLEDGMENT or pkg_type == NOTIFICATIONS:
                owner_uid = check_points.get_value('OwnerPkg')
                dsp_uid = select()
                
                if owner_uid not in dsp_uid:
                    fs.mv(self.path_to_pkg, SED_IN)
                    if SEND_INFO_FILES is True:
                        fs.mv(self.path_to_info_file, SED_INFO_FILES_IN)
                
                if owner_uid in dsp_uid:
                    fs.mv(self.path_to_pkg, DSP_IN)
                    if SEND_INFO_FILES is True:
                        fs.mv(self.path_to_info_file, DSP_INFO_FILES_IN)
                    
                    
            
    if pkg_dir == TMP_SED:
        pass

    if pkg_dir == TMP_DSP:
        pass
        
def router(path_to_pkg: str, path_to_exchange_dir: str | list):
    check_points = CheckPoints(path_to_pkg)
    fs = FileSystem()
    
    pkg_name = os.path.basename(path_to_pkg)
    pkg_dir = os.path.basename(path_to_pkg)
    path_to_info_file = os.path.join(CREATE_INFO_FILES, pkg_name + '.json')
    
    if isinstance(path_to_exchange_dir, list):
        path_to_exchange_dir_sed = path_to_exchange_dir[0]
        path_to_exchange_dir_dsp = path_to_exchange_dir[1]
    
    pkg_type = check_points.get_value('Type')
    dsp_status = check_points.get_value('Dsp')
    
    def send_info_msg():
        """Функция для отправки Информационных сообщений в конечные директории
        """
        # Делаем резервную копию информационных файлов для админки
        fs.cp(path_to_info_file, BACKUP_INFO_FILES)
        
        # Рассылаем информационные файлы
        if pkg_dir == TMP_MEDO:
            if dsp_status is False:
                fs.mv(path_to_info_file, SED_INFO_FILES_IN)
            elif dsp_status is True:
                fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
            else:
                fs.mv(path_to_info_file, SED_INFO_FILES_IN)
                fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
        
        if pkg_dir == TMP_SED:
            fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
        
        if pkg_dir == TMP_DSP:
            fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
    
    def check_error_read_xml():
        for key, value in check_points.get_value('Data').items():
            if value is None or value is False:
                return False
        return True
    
    # Проверяем пакет на ошибки во время чтения xml файла
    result_read_xml = check_error_read_xml()
    if result_read_xml is False:
        logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - XML Error')
        
        fs.mv(path_to_pkg, BLOCKED_XML)

        check_points.set_value('Send', False)
        check_points.set_value('SendTime', False)
        send_info_msg()
        return
    
    # Проверяем, что пакет не прошел проверку на Консистентность
    if USE_CONTENT_FILTER is True and check_points.get_value('Content') is False:
        logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - Content Error')
        
        fs.mv(path_to_pkg, BLOCKED_CONTENT)
        
        check_points.set_value('Send', False)
        check_points.set_value('SendTime', False)
        send_info_msg()
        return

    # Проверяем, что пакет не прошел проверку содержащихся архивов
    if check_points.get_value('Zip') is False:
        logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - Zip Error')
        
        fs.mv(path_to_pkg, BLOCKED_ZIP)

        check_points.set_value('Send', False)
        check_points.set_value('SendTime', False)
        send_info_msg()
        return
    
    # Проверяем, что пакет не прошел проверку белого списка расширений файлов в пакете
    if USE_WHITE_LIST_FILTER is True and check_points.get_value('WhiteList') is False:
        logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - WhiteList Error')
        
        fs.mv(path_to_pkg, BLOCKED_WHITE_LIST)

        check_points.set_value('Send', False)
        check_points.set_value('SendTime', False)
        send_info_msg()
        return
    
    if pkg_dir == TMP_MEDO:
        if pkg_type == DOCUMENT or pkg_type == CONTAINER:
            if dsp_status is False:
                fs.mv(path_to_pkg, path_to_exchange_dir_sed)
                if SEND_INFO_FILES is True:
                    fs.mv(path_to_info_file, SED_INFO_FILES_IN)
            
            if dsp_status is True:
                if OPERATING_MODE == 1:
                    fs.mv(path_to_pkg, path_to_exchange_dir_sed)
                    if SEND_INFO_FILES is True:
                        fs.mv(path_to_info_file, SED_INFO_FILES_IN)
                
                if OPERATING_MODE == 2:
                    fs.mv(path_to_pkg, path_to_exchange_dir_dsp)
                    if SEND_INFO_FILES is True:
                        fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
                    if SENDING_MODE == 1:
                        
                    if SENDING_MODE == 2:
                        pass
                            
        if pkg_type == ACKNOWLEDGMENT or pkg_type == NOTIFICATIONS:
            pass
    
    if pkg_dir == TMP_SED:
        pass

    if pkg_dir == TMP_DSP:
        pass
        
    
def run_routing(search_dir: str, path_to_exchange_dir: str | list):
    paths_to_pkgs_list = get_pkgs_list(search_dir)
    if len(paths_to_pkgs_list) == 0:
        return
    
    # Получаем кол-во ядер процессора для регулировки кол-ва создаваемых потоков
    cpu_count = os.cpu_count() or 1  # Получаем количество доступных CPU
    max_workers = cpu_count * 3  # Увеличиваем количество потоков для I/O-bound задач
    
    # Запускаем потоки для копирования валидных пакетов во временную директория для обработки
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        for path_to_pkg in paths_to_pkgs_list:
            executor.submit(router, path_to_pkg)    
                
def start():  
    # Создаем структуру состоящую из директории поиска и временной директории для обработки для каждого направления движения пакетов.
    
    paths = [TMP_MEDO, TMP_SED, TMP_DSP]
    
    # Запускаем процесс отдельный процесс для каждого направления
    with ProcessPoolExecutor() as executor:
        for path in paths:
            executor.submit(run_routing, path)