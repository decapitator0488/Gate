import os
import shutil

from utils.hasher import get_file_hash

def __exception_access(pkg_name: str):
    """
    Функция обработки исключения доступа к файлу
    
    Args:
        name_folder (str): Имя папки сообщения
        config (dict): Конфигурация программы
    """
    bl = '/usr/lib/GateApp/badbackup/CheckAccess/'
    
    try:
        os.makedirs(os.path.join(bl, pkg_name), exist_ok=True)
    except Exception as e:
        print(e)

 
def cp(src: str,
       dst: str) -> bool:
    """Функция копирования доработанная, для копирования без привязки к ОС
    и с реализованными механизмами защиты

    Args:
        src (str): Исходный путь
        dst (str): Директория для копирования
        
    Returns:
        bool: True Если успешно, в противном случае False
    """
    in_sed = '/GateApp/share/ServerSed/InSed'
    in_info_sed = '/GateApp/share/ServerSed/InInfoSed'
    out_info_sed = '/GateApp/share/ServerSed/OutInfoSed'
    
    storage_in_sed = '/usr/lib/GateApp/tmp/sedBackupContainers'
    storage_in_info_sed = '/usr/lib/GateApp/tmp/sedBackupInfoFiles'
    storage_out_info_sed = '/usr/lib/GateApp/tmp/fromSedBackupInfoFiles'

    pkg_name = (os.path.basename(src))
    
    def sub_cp(src: str, dst: str):
        LINUX_COPY = 'cp -rf "{}" "{}"'
        USE_INTEGRITY_CONTROL = False
        
        file_name = os.path.basename(src)
        
        if USE_INTEGRITY_CONTROL is True:
            first_hash = get_file_hash(src)
            print("Контрольная сумма копируемого файла {}: {} ".format(src, first_hash))
        
        try:
            os.system(LINUX_COPY.format(src, dst))
        except PermissionError:
            __exception_access(pkg_name)
            print("PermissionError: Ошибка копирования файла {}  из директории {} в директорию {}".format(file_name, os.path.dirname(src), dst))
        except Exception as e:
            print("UnknownError({}): Ошибка копирования файла {}  из директории {} в директорию {}".format(e, file_name, os.path.dirname(src), dst))
        else:   
            print("Файл {} скопирован из директории {} в директорию {}".format(file_name, os.path.dirname(src), dst))
        
        if USE_INTEGRITY_CONTROL is True:
            second_hash = get_file_hash(os.path.join(dst, file_name))
            print("Контрольная сумма скопированного файла {}: {} ".format(os.path.join(dst, file_name), second_hash))
        
        if USE_INTEGRITY_CONTROL is True and first_hash != second_hash:
            sub_cp(src, dst)
    
    
    def cp_pkg(src: str, dst: str):
        other_files = []
        crv_files = []
        new_dst = os.path.join(dst, pkg_name)
        
        os.makedirs(new_dst, exist_ok=True)
        
        print("Копируем сообщение {} из директории {} в директорию {}".format(pkg_name, os.path.dirname(src), dst))
    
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
        print("Список файлов в исходном сообщении {}: {}".format(pkg_name, src_list))
        
        new_dst_list = os.listdir(new_dst)
        new_dst_list.sort()
        print("Список файлов в переданном сообщении {}: {}".format(pkg_name, new_dst_list))
        
        if src_list != new_dst_list:
            print("переданное сообщение {} не соответствует исходному".format(pkg_name))
            cp_pkg(src, dst)
    
    
    if os.path.exists(src) is False:
        print("Исходный путь для копирования не найден: {}".format(src))
        return False
    
    if os.path.exists(dst) is False:
        if in_sed in dst:
            print("Сетевая директория для получения сообщений на сервере СЭД {} не найдена".format(dst))
            cp_pkg(src, storage_in_sed)
            return True
        elif in_info_sed in dst:
            print("Сетевая директория для получения информационных сообщений на сервере СЭД {} не найдена".format(dst))
            cp_pkg(src, storage_in_info_sed)
            return True
        elif out_info_sed in dst:
            print("Сетевая директория для получения информационных сообщений на сервере СЭД {} не найдена".format(dst))
            cp_pkg(src, storage_out_info_sed)
            return True
        else:
            print("Директория куда будет скопирован файл не найдена: {}".format(dst))
            return False
    else:
        if in_sed in dst and os.path.ismount(dst) is False:
            print("Сетевая директория для получения сообщений на сервере СЭД {} не смонтирована".format(dst))
            cp_pkg(src, storage_in_sed)
            return True
        elif in_info_sed in dst and os.path.ismount(dst) is False:
            print("Сетевая директория для получения информационных сообщений на сервере СЭД {} не смонтирована".format(dst))
            cp_pkg(src, storage_in_info_sed)
            return True
        elif out_info_sed in dst and os.path.ismount(dst):
            print("Сетевая директория для получения информационных сообщений на сервере СЭД {} не смонтирована".format(dst))  
            cp_pkg(src, storage_out_info_sed)
            return True
    
    if os.path.isfile(src):
        sub_cp(src, dst)
    else:
        cp_pkg(src, dst)
    
    return True


def rm(src: str) -> bool:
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
        print("Исходный файл для удаления не найден по пути {}".format)
    
    try:
        if os.path.isdir(src):
            shutil.rmtree(src)
        else:
            os.remove(src)
    except PermissionError:
        __exception_access(pkg_name)
        print("PermissionError: Ошибка удаления файла {}  из директории {}".format(pkg_name, os.path.dirname(src)))
        return False
    except Exception as e:
        print("UnknownError({}): Ошибка удаления файла {}  из директории {}".format(e, pkg_name, os.path.dirname(src)))
        return False

    if os.path.exists(src) is False:
        print("Файл {} удален".format(src))
        return True
    else:
        print("Ошибка удаления файла {}".format(src))
        rm(src)


def mv(src: str,
       dst: str) -> bool: 
    """Функция перемещения, доработанная для перемещения без привязки к ОС
    и с реализованными механизмами защиты

    Args:
        src (str): Исходный путь
        config (dict): Конфигурация программы
        
    Returns:
        bool: True Если успешно, в противном случае False
    """
    cp_result = cp(src,
                   dst)
    if cp_result is not True:
        print("Ошибка перемещения в процессе копирования файла {}".format(src))
        return False
    
    rm_result = rm(src)
    if rm_result is not True:
        print("Ошибка перемещения в процессе удаления файла {}".format(src))
        return False
    return True