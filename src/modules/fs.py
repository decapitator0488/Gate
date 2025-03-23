import os
from shutil import copy2, rmtree

from modules.logger import Logger
from utils.hasher import get_file_hash
from utils.var import *


logger = Logger()

class FileSystem:
    def __exception_access(self, pkg_name: str):
        """
        Функция обработки исключения доступа к файлу
        
        Args:
            name_folder (str): Имя папки сообщения
            config (dict): Конфигурация программы
        """       
        try:
            os.makedirs(os.path.join(BLOCKED_BLACK_LIST, pkg_name), exist_ok=True)
        except Exception as e:
            logger.print_error_log(e)
        
    def cp(self, src: str, dst: str) -> bool:
        pkg_name = os.path.basename(src)
        
        def sub_cp(src: str, dst: str):
            file_name = os.path.basename(src)
            
            if USE_INTEGRITY_CONTROL is True:
                first_hash = get_file_hash(src)
                logger.print_debug_log("Контрольная сумма копируемого файла {}: {} ".format(src, first_hash))
            
            try:
                copy2(src, os.path.join(dst, file_name))
            except PermissionError:
                self.__exception_access(pkg_name)
                logger.print_error_log("PermissionError: Ошибка копирования файла {}  из директории {} в директорию {}".format(file_name, os.path.dirname(src), dst))
            except Exception as e:
                self.__exception_access(pkg_name)
                logger.print_error_log("UnknownError({}): Ошибка копирования файла {}  из директории {} в директорию {}".format(e, file_name, os.path.dirname(src), dst))
                
            if USE_INTEGRITY_CONTROL is True:
                second_hash = get_file_hash(os.path.join(dst, file_name))
                logger.print_debug_log("Контрольная сумма скопированного файла {}: {} ".format(os.path.join(dst, file_name), second_hash))
            
            if USE_INTEGRITY_CONTROL is True and first_hash != second_hash:
                sub_cp(src, dst)
    
        def cp_pkg(src: str, dst: str):
            other_files = []
            crv_files = []
            new_dst = os.path.join(dst, pkg_name)
            
            os.makedirs(new_dst, exist_ok=True)
            
            logger.print_debug_log("Копируем сообщение {} из директории {} в директорию {}".format(pkg_name, os.path.dirname(src), dst))
        
            for find_file in os.listdir(src):
                if find_file.endswith(".ltr") or find_file.endswith(".ini"):
                    crv_files.append(find_file)
                else:
                    other_files.append(find_file)
                    
            for find_file in other_files:
                path_to_f_file = os.path.join(src, find_file)
                sub_cp(path_to_f_file, new_dst)
            
            for find_file in crv_files:
                path_to_f_file = os.path.join(src, find_file)                 
                sub_cp(path_to_f_file, new_dst)
                
            src_list = os.listdir(src)
            src_list.sort()
            logger.print_debug_log("Список файлов в исходном сообщении {}: {}".format(pkg_name, src_list))
            
            new_dst_list = os.listdir(new_dst)
            new_dst_list.sort()
            logger.print_debug_log("Список файлов в переданном сообщении {}: {}".format(pkg_name, new_dst_list))
            
            if src_list != new_dst_list:
                logger.print_error_log("переданное сообщение {} не соответствует исходному".format(pkg_name))
                cp_pkg(src, dst)

        if os.path.exists(src) is False:
            logger.print_error_log("Исходный путь для копирования не найден: {}".format(src))
            return False
        
        if os.path.exists(dst) is False:
            if SED_IN in dst:
                logger.print_error_log("Сетевая директория для получения сообщений на сервере СЭД {} не найдена".format(dst))
                cp_pkg(src, STORAGE_PKG)
                return True
            elif SED_INFO_FILES_IN in dst:
                logger.print_error_log("Сетевая директория для получения информационных сообщений на сервере СЭД {} не найдена".format(dst))
                sub_cp(src, STORAGE_INFO_FILES_IN)
                return True
            elif SED_INFO_FILES_OUT in dst:
                logger.print_error_log("Сетевая директория для получения информационных сообщений на сервере СЭД {} не найдена".format(dst))
                sub_cp(src, STORAGE_INFO_FILES_OUT)
                return True
            else:
                logger.print_error_log("Директория куда будет скопирован файл не найдена: {}".format(dst))
                return False
        else:
            if SED_IN in dst and os.path.ismount(dst) is False:
                logger.print_error_log("Сетевая директория для получения сообщений на сервере СЭД {} не смонтирована".format(dst))
                cp_pkg(src, STORAGE_PKG)
                return True
            elif SED_INFO_FILES_IN in dst and os.path.ismount(dst) is False:
                logger.print_error_log("Сетевая директория для получения информационных сообщений на сервере СЭД {} не смонтирована".format(dst))
                sub_cp(src, STORAGE_INFO_FILES_IN)
                return True
            elif SED_INFO_FILES_OUT in dst and os.path.ismount(dst):
                logger.print_error_log("Сетевая директория для получения информационных сообщений на сервере СЭД {} не смонтирована".format(dst))  
                sub_cp(src, STORAGE_INFO_FILES_OUT)
                return True
        
        if os.path.isfile(src):
            sub_cp(src, dst)
        else:
            cp_pkg(src, dst)
        
        return True
    
    def rm(self, src: str) -> bool:
        """Функция удаления, доработанная для удаления без привязки к ОС
        и с реализованными механизмами защиты

        Args:
            src (str): Исходный путь
            config (dict): Конфигурация программы
            
        Returns:
            bool: True Если успешно, в противном случае False
        """
        pkg_name = (os.path.basename(src))
        
        if os.path.exists(src) is False:
            logger.print_error_log("Исходный файл для удаления не найден по пути {}".format)
        
        try:
            if os.path.isdir(src):
                rmtree(src)
            else:
                os.remove(src)
        except PermissionError:
            self.__exception_access(pkg_name)
            logger.print_error_log("PermissionError: Ошибка удаления файла {}  из директории {}".format(pkg_name, os.path.dirname(src)))
            return False
        except Exception as e:
            logger.print_error_log("UnknownError({}): Ошибка удаления файла {}  из директории {}".format(e, pkg_name, os.path.dirname(src)))
            return False

        if os.path.exists(src) is False:
            logger.print_debug_log("Файл {} удален".format(src))
            return True
        else:
            logger.print_error_log("Ошибка удаления файла {}".format(src))
            self.rm(src)
    
    def mv(self, src: str, dst: str) -> bool:
        """Функция перемещения, доработанная для перемещения без привязки к ОС
        и с реализованными механизмами защиты

        Args:
            src (str): Исходный путь
            config (dict): Конфигурация программы
            
        Returns:
            bool: True Если успешно, в противном случае False
        """
        cp_result = self.cp(src, dst)
        if cp_result is not True:
            logger.print_error_log("Ошибка перемещения в процессе копирования файла {}".format(src))
            return False
        
        rm_result = self.rm(src)
        if rm_result is not True:
            logger.print_error_log("Ошибка перемещения в процессе удаления файла {}".format(src))
            return False
        
        return True