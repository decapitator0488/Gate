from modules.logger import Logger

db_path = '/GateApp/bin/DataBase'

logger = Logger()

def insert(uid: str):
    try:
        with open(db_path, 'a') as file:
            file.write(uid + '\n')
    except Exception as e:
        logger.print_error_log("Ошибка записи UID в файл DataBase {}: [{}]".format(db_path, e))
    else:
        logger.print_debug_log("UID {} добавлен в файл".format(uid))

      
def select():
    try:
        with open(db_path, 'r') as file:
            uid_data = file.read()
    except Exception as e:
        logger.print_error_log("Ошибка чтения данных из файла DataBase {}: [{}]".format(db_path, e))
    else:
        return uid_data