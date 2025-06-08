import os
from datetime import datetime
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

from utils.searcher import get_pkgs_list
from utils.uid import insert_uid_dsp_pkg

from modules.logger import Logger
from modules.fs import FileSystem
from modules.checkpoints import CheckPoints
from modules.dsp import DspHandler
from modules.error import ErrorHandlers

from utils.var import *


logger = Logger(log_file='router.log')
fs = FileSystem()

class Router():
    def __init__(self, path_to_pkg: str):
        """Инициализация класса маршрутизации пакетов МЭДО

        Args:
            path_to_pkg (str): Путь до пакета МЭДО
        """
        # Создаем экземпляр класса CheckPoints для обрабатываемого пакета
        self.check_points = CheckPoints(path_to_pkg)
        # Создаем экземпляр класса DspHandler для записи uid ДСП сообщений
        self.dsp_handler = DspHandler(path_to_pkg)
        # Создания экземпляр класса ErrorHandlers для обработки ошибок
        self.error_handlers = ErrorHandlers(path_to_pkg, self.check_points)
        
        self.path_to_pkg = path_to_pkg # Путь до пакета
        self.pkg_name = os.path.basename(path_to_pkg) # Имя пакета
        self.pkg_dir = os.path.dirname(path_to_pkg) # Директория в который находится пакет
        
        self.path_to_info_file = os.path.join(CREATE_INFO_FILES, self.pkg_name + '.json') # Путь до информационного файла с информацией о передаваемом пакете

        self.dsp_status = self.check_points.get_value('Dsp')
        
        self.routing_pkg()

    def _update_info_file(self):
        self.check_points.set_value('Send', True)
                
        current_time = datetime.now()
        formatted_time = current_time.strftime("%H:%M:%S")
        self.check_points.set_value('SendTime', formatted_time)
        self.check_points.save_info_file()
    
    def _handle_medo_pkg(self):
        """Обрабатывает пакет от ГУ МЭДО, перемещая его и информационные файлы в целевые директории. \n
        Учитывает статус ДСП, режим работы (OPERATING_MODE) и режим отправки (SENDING_MODE)."""
        # Режим без выделенного контура для обработки ДСП
        if OPERATING_MODE == 1:
            if fs.cp(os.path.join(BACKUP_IN, self.pkg_name), SED_IN):
                logger.print_info_log('Сообщение {} отправлено на Сервер СЭД'.format(self.pkg_name))
                
                self._update_info_file()
            
                if SEND_INFO_FILES is True:
                    if fs.cp(self.path_to_info_file, SED_INFO_FILES_IN):
                        logger.print_info_log('Информационное сообщение для сообщения {} отправлено на Сервер СЭД'.format(self.pkg_name))
            
            fs.rm(self.path_to_pkg)
        
        # Режим с выделенным контуром для обработки ДСП
        elif OPERATING_MODE == 2:
            # Режим смешенной отправки пакетов МЭДО
            if SENDING_MODE == 1:
                # Если сообщение с ограничительной пометкой ДСП
                if self.dsp_status is True:
                    if fs.cp(os.path.join(BACKUP_IN, self.pkg_name), DSP_IN):
                        logger.print_info_log('Сообщение {} отправлено на АРМ ДСП'.format(self.pkg_name))
                        
                        self._update_info_file()
                        
                        if SEND_INFO_FILES is True:
                            if fs.cp(self.path_to_info_file, DSP_INFO_FILES_IN):
                                logger.print_info_log('Информационное сообщение для сообщения {} отправлено на АРМ ДСП'.format(self.pkg_name))
                    
                    self.dsp_handler.clean_dsp_content()
                    
                    if fs.cp(self.path_to_pkg, SED_IN):
                        logger.print_info_log('Сообщение {} c очищенным ДСП содержимым отправлено на Сервер СЭД'.format(self.pkg_name))
                        
                        self._update_info_file()

                        if SEND_INFO_FILES is True:
                            if fs.cp(self.path_to_info_file, SED_INFO_FILES_IN):
                                logger.print_info_log('Информационное сообщение для сообщения {} отправлено на Сервер СЭД'.format(self.pkg_name))
                
                # Если сообщение без ограничительной пометки ДСП
                elif self.dsp_status is False:
                    if fs.cp(os.path.join(BACKUP_IN, self.pkg_name), SED_IN) and fs.cp(os.path.join(BACKUP_IN, self.pkg_name), DSP_IN):
                        logger.print_info_log('Сообщение {} отправлено на Сервер СЭД и АРМ ДСП'.format(self.pkg_name))
                        
                        self._update_info_file()
                        
                        if SEND_INFO_FILES is True:
                            if fs.cp(self.path_to_info_file, SED_INFO_FILES_IN):
                                logger.print_info_log('Информационное сообщение для сообщения {} отправлено на Сервер СЭД'.format(self.pkg_name))
                            if fs.cp(self.path_to_info_file, DSP_INFO_FILES_IN):
                                logger.print_info_log('Информационное сообщение для сообщения {} отправлено на АРМ ДСП'.format(self.pkg_name))
            
            # Режим раздельной отправки пакетов МЭДО
            elif SENDING_MODE == 2:
                # Если сообщение с ограничительной пометкой ДСП
                if self.dsp_status is True:
                    if fs.cp(os.path.join(BACKUP_IN, self.pkg_name), DSP_IN):
                        logger.print_info_log('Сообщение {} отправлено на АРМ ДСП'.format(self.pkg_name))
                        
                        self._update_info_file()
                        
                        if SEND_INFO_FILES is True:
                            if fs.cp(self.path_to_info_file, DSP_INFO_FILES_IN):
                                logger.print_info_log('Информационное сообщение для сообщения {} отправлено на АРМ ДСП'.format(self.pkg_name))
                
                # Если сообщение без ограничительной пометки ДСП
                elif self.dsp_status is False:
                    if fs.cp(os.path.join(BACKUP_IN, self.pkg_name), SED_IN):
                        logger.print_info_log('Сообщение {} отправлено на Сервер СЭД'.format(self.pkg_name))
                        
                        self._update_info_file()
                        
                        if SEND_INFO_FILES is True:
                            if fs.cp(self.path_to_info_file, SED_INFO_FILES_IN):
                                logger.print_info_log('Информационное сообщение для сообщения {} отправлено на Сервер СЭД'.format(self.pkg_name))
    
    def _handle_sed_pkg(self):
        """Обрабатывает пакет от Сервера СЭД, перемещая его и информационные файлы в целевые директории. \n
        Учитывает статус ДСП, режим работы (OPERATING_MODE) и режим отправки (SENDING_MODE)."""
        # Режим без выделенного контура для обработки ДСП
        if OPERATING_MODE == 1:
            if fs.cp(os.path.join(BACKUP_OUT, self.pkg_name), MEDO_OUT):
                logger.print_info_log('Сообщение {} отправлено в ГУ МЭДО'.format(self.pkg_name))
                
                self._update_info_file()
                
                if SEND_INFO_FILES is True:
                    if fs.cp(self.path_to_info_file, SED_INFO_FILES_OUT):
                        logger.print_info_log('Информационное сообщение для сообщения {} отправлено на Сервер СЭД'.format(self.pkg_name))
        
        # Режим с выделенным контуром для обработки ДСП
        elif OPERATING_MODE == 2:
            # Если сообщение с ограничительной пометкой ДСП
            if self.dsp_status is True:
                 if fs.cp(os.path.join(BACKUP_OUT, self.pkg_name), BLOCKED_DSP):
                    logger.print_info_log('Сообщение {} отправлено в ГУ МЭДО'.format(self.pkg_name))
                    
                    self._update_info_file()
                    
                    if SEND_INFO_FILES is True:
                        if fs.cp(self.path_to_info_file, SED_INFO_FILES_OUT):
                            logger.print_info_log('Информационное сообщение для сообщения {} отправлено на Сервер СЭД'.format(self.pkg_name))
            
            # Если сообщение без ограничительной пометки ДСП
            elif self.dsp_status is False:
                if fs.cp(os.path.join(BACKUP_OUT, self.pkg_name), MEDO_OUT):
                    logger.print_info_log('Сообщение {} отправлено в ГУ МЭДО'.format(self.pkg_name))
                    
                    self.check_points.set_value('Send', False)
                    
                    if SEND_INFO_FILES is True:
                        if fs.cp(self.path_to_info_file, SED_INFO_FILES_OUT):
                            logger.print_info_log('Информационное сообщение для сообщения {} отправлено на Сервер СЭД'.format(self.pkg_name))
    
    def _handle_dsp_pkg(self):
        """Обрабатывает пакет от АРМ ДСП, перемещая его и информационные файлы в целевые директории. \n
        Учитывает статус ДСП, режим работы (OPERATING_MODE) и режим отправки (SENDING_MODE)."""
        # Режим без выделенного контура для обработки ДСП
        if OPERATING_MODE == 1:
            ...
        # Режим с выделенным контуром для обработки ДСП
        elif OPERATING_MODE == 2:
            uid_pkg = self.check_points.get_value('UidPkg')
            uid_doc_in_pkg = self.check_points.get_value('UidDocInPkg')
                    
            insert_uid_dsp_pkg(uid_pkg)
            insert_uid_dsp_pkg(uid_doc_in_pkg)
            
            if fs.cp(os.path.join(BACKUP_OUT, self.pkg_name), MEDO_OUT):
                logger.print_info_log('Сообщение {} отправлено в ГУ МЭДО'.format(self.pkg_name))
                
                self.check_points.set_value('Send', False)
                
                if SEND_INFO_FILES is True:
                    if fs.cp(self.path_to_info_file, DSP_INFO_FILES_OUT):
                        logger.print_info_log('Информационное сообщение для сообщения {} отправлено на Сервер СЭД'.format(self.pkg_name))
    
    def routing_pkg(self):
        if self.error_handlers.check_errors() is False:
            return
        
        if self.pkg_dir == TMP_MEDO:
            self._handle_medo_pkg()
        elif self.pkg_dir == TMP_SED:
            self._handle_sed_pkg()
        elif self.pkg_dir == TMP_DSP:
            self._handle_dsp_pkg()
            
        fs.rm(self.path_to_pkg)
        fs.cp(self.path_to_info_file, BACKUP_INFO_FILES)
        fs.rm(self.path_to_info_file)
        
    
def run_routing(search_dir: str):
    paths_to_pkgs_list = get_pkgs_list(search_dir)
    if len(paths_to_pkgs_list) == 0:
        return
    
    # Получаем кол-во ядер процессора для регулировки кол-ва создаваемых потоков
    cpu_count = os.cpu_count() or 1  # Получаем количество доступных CPU
    max_workers = cpu_count * THREAD_MULTIPLIER  # Увеличиваем количество потоков для I/O-bound задач
    
    # Запускаем потоки для копирования валидных пакетов во временную директория для обработки
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        for path_to_pkg in paths_to_pkgs_list:
            executor.submit(Router, path_to_pkg)    

             
def start():
    # Создаем структуру состоящую из директории поиска и временной директории для обработки для каждого направления движения пакетов.
    
    paths = [TMP_MEDO, TMP_SED, TMP_DSP]
    
    # Запускаем процесс отдельный процесс для каждого направления
    with ProcessPoolExecutor() as executor:
        for path in paths:
            executor.submit(run_routing, path)