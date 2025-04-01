import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

from utils.searcher import get_pkgs_list
from utils.checkpoints import CheckPoints
from utils.dsp_uid import insert, select
from modules.logger import Logger
from modules.fs import FileSystem

from utils.var import *


fs = FileSystem()
logger = Logger(log_file='Router.log')

def __get_direction(path: str) -> str:
    """Функция получения направления сообщения\n
    Args:
        path (str): Каталог в котом найдено сообщение

    Returns:
        str: Флаг направления(Medo, Dsp, Sed)
    """
    medo_flag = path.find(TMP_MEDO)
    sed_flag = path.find(TMP_SED)
    dsp_flag = path.find(TMP_DSP)

    if medo_flag != -1:
        flag_sender = "Medo"
    elif sed_flag != -1:
        flag_sender = "Sed"
    elif dsp_flag != -1:
        flag_sender = "Dsp"
    else:
        flag_sender = None

    return flag_sender

def router(path_to_pkg: str):
    pkg_name = os.path.basename(path_to_pkg)
    info_pkg_dir = '/usr/lib/GateApp/tmp/InfoFiles'
    extension = '.json'
    path_to_info_file = os.path.join(info_pkg_dir, pkg_name + extension)
    
    check_points = CheckPoints(path_to_pkg)
    
    flag_sender = __get_direction(os.path.dirname(path_to_pkg))
    
    for folder in os.listdir(path_to_pkg):
        path_to_folder = os.path.join(path_to_pkg, folder)
        if os.path.isdir(path_to_folder):
            fs.rm(path_to_folder)
            
    def send_cp():
        if check_points.get_value('SendReady') is None:
            check_points.set_value('SendReady', True)
                
        if check_points.get_value('Send') is None:
            check_points.set_value('Send', True)
            
        # Записываем время отправки пакета
        if check_points.get_value('SendTime') is None:
            current_time = datetime.now()
            formatted_time = current_time.strftime("%H:%M:%S")
            check_points.set_value('SendTime', formatted_time)
        
        check_points.save_info_file()
    
    def backup_cp():
        if check_points.get_value('SendReady') is None:
            check_points.set_value('SendReady', True)
                
        if check_points.get_value('Send') is None:
            check_points.set_value('Send', False)
            
        # Записываем время отправки пакета
        if check_points.get_value('SendTime') is None:
            check_points.set_value('SendTime', False)
        
        check_points.save_info_file()

                
    if USE_CONTENT_FILTER is True and check_points.get_value('Content') is False:
        logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - Content Error')
        fs.mv(path_to_pkg, BLOCKED_CONTENT)
        backup_cp()
        if flag_sender == 'Medo':
            dsp_tag = check_points.get_value('Dsp')
            if dsp_tag is True:
                fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
            else:
                fs.mv(path_to_info_file, SED_INFO_FILES_IN)
        elif flag_sender == 'Sed':
            fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
        elif flag_sender == 'Dsp':
            fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
        return
                    
    if check_points.get_value('Zip') is False:
        logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - Zip Error')
        fs.mv(path_to_pkg, BLOCKED_ZIP)
        backup_cp()
        if flag_sender == 'Medo':
            dsp_tag = check_points.get_value('Dsp')
            if dsp_tag is True:
                fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
            else:
                fs.mv(path_to_info_file, SED_INFO_FILES_IN)
        elif flag_sender == 'Sed':
            fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
        elif flag_sender == 'Dsp':
            fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
        return
    
    if USE_WHITE_LIST_FILTER is True and check_points.get_value('WhiteList') is False:
        logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - WhiteList Error')
        fs.mv(path_to_pkg, BLOCKED_WHITE_LIST)
        backup_cp()
        if flag_sender == 'Medo':
            dsp_tag = check_points.get_value('Dsp')
            if dsp_tag is True:
                fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
            else:
                fs.mv(path_to_info_file, SED_INFO_FILES_IN)
        elif flag_sender == 'Sed':
            fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
        elif flag_sender == 'Dsp':
            fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
        return
    
    if check_points.get_value('Type') == DOCUMENT or check_points.get_value('Type') == CONTAINER:
        dsp_tag = check_points.get_value('Dsp')
        if dsp_tag != None:
            if str(dsp_tag).lower() in DSP_MARKS:
                if flag_sender == 'Medo':
                    fs.mv(path_to_pkg, DSP_IN)
                    send_cp()
                    fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
                elif flag_sender == 'Sed':
                    fs.mv(path_to_pkg, BLOCKED_DSP)
                    send_cp()
                    fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
                elif flag_sender == 'Dsp':
                    uid_pkg = check_points.get_value('UidPkg')
                    uid_doc_in_pkg = check_points.get_value('UidDocInPkg')
                    if uid_pkg != None:
                        insert(uid_pkg)
                    if uid_pkg != None:
                        insert(uid_doc_in_pkg)
                    fs.mv(path_to_pkg, MEDO_OUT)
                    send_cp()
                    fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
            else:
                if flag_sender == 'Medo':
                    fs.mv(path_to_pkg, SED_IN)
                    send_cp()
                    fs.mv(path_to_info_file, SED_INFO_FILES_IN)
                elif flag_sender == 'Sed':
                    fs.mv(path_to_pkg, MEDO_OUT)
                    send_cp()
                    fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
                elif flag_sender == 'Dsp':
                    fs.mv(path_to_pkg, MEDO_OUT)
                    send_cp()
                    fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
        else:
            if flag_sender == 'Medo':
                fs.mv(path_to_pkg, SED_IN)
                send_cp()
                fs.mv(path_to_info_file, SED_INFO_FILES_IN)
            elif flag_sender == 'Sed':
                fs.mv(path_to_pkg, MEDO_OUT)
                send_cp()
                fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
            elif flag_sender == 'Dsp':
                fs.mv(path_to_pkg, MEDO_OUT)
                send_cp()
                fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)

    if check_points.get_value('Type') == ACKNOWLEDGMENT or check_points.get_value('Type') == NOTIFICATIONS:
        if flag_sender == 'Medo':
            owner_dsp_uid = select()
            owner_uid = check_points.get_value('OwnerPkg')
            if owner_uid in owner_dsp_uid:
                fs.mv(path_to_pkg, DSP_IN)
                send_cp()
                fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
            else:
                fs.mv(path_to_pkg, SED_IN)
                send_cp()
                fs.mv(path_to_info_file, SED_INFO_FILES_IN)
        elif flag_sender == 'Sed':
            fs.mv(path_to_pkg, MEDO_OUT)
            send_cp()
            fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
        elif flag_sender == 'Dsp':
            fs.mv(path_to_pkg, MEDO_OUT)
            send_cp()
            fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
         

def run_routing(search_dir: str):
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