import os

from modules.logger import Logger


logger = Logger()

core_dir = (os.path.abspath(os.curdir)) # Путь до корневой директории программы
dsp_uid_storage = os.path.join(core_dir, 'DspUidStorage')

def insert_uid_dsp_pkg(uid: str):
    try:
        with open(dsp_uid_storage, 'a') as file:
            file.write(uid + '\n')
    except Exception as e:
        logger.print_error_log("Ошибка записи UID в файл DspUidStorage {}: [{}]".format(dsp_uid_storage, e))
    else:
        logger.print_debug_log("UID {} добавлен в файл".format(uid))

def select_all_uid_dsp_pkg():
    try:
        with open(dsp_uid_storage, 'r') as file:
            uid_data = file.read()
    except Exception as e:
        logger.print_error_log("Ошибка чтения данных из файла DspUidStorage {}: [{}]".format(dsp_uid_storage, e))
    else:
        return uid_data