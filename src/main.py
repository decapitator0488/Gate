from modules.logger import Logger
from modules.env import check_and_create_dirs_for_execution


logger = Logger()

def main():
    pass


if __name__ == '__main__':
    logger.print_debug_log('[Проверка окружения...]')
    check_and_create_dirs_for_execution()
    logger.print_debug_log('[Проверка окружения...]')
    main()