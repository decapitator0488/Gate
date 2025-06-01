from modules.logger import Logger
from modules.env import check_and_create_dirs_for_execution

import receiver
import processing
import router


logger = Logger()

def main():
    """Функция входа в программу
    """
    receiver.start()
    processing.start()
    router.start()

if __name__ == '__main__':
    logger.print_debug_log('[Проверка окружения...]')
    check_and_create_dirs_for_execution()
    logger.print_debug_log('[Проверка окружения выполнена...]')
    while True:
        try:
            main()
        except Exception as e:
            logger.print_error_log("Ошибка выполнения программы: [{}]".format(e))