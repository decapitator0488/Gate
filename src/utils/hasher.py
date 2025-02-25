from zlib import crc32
from modules.logger import Logger


logger = Logger()

def get_file_hash(path):
    try:
        with open(path, 'rb') as f:
            data = f.read()
            return crc32(data)
    except Exception as e:
        logger.print_error_log('Ошибка расчета хэш-суммы для файла {}. {}'.format(path, e))
        return 0