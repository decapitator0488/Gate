import os

from modules.logger import Logger
from utils.var import config, SEND_INFO_FILES, SEND_AUTO_RESPONSE


logger = Logger()

def check_and_create_dirs_for_execution():
    """Функция проверки наличия необходимых директорий для работы программы
    """
    def check_dir_exist(path: str) -> None:
        """Функция проверки наличия директории,
        Если директория отсутствует то создается автоматически

        Args:
            path (str): Путь из файла конфигурации
        """
        if os.path.exists(path) is False:
            logger.print_debug_log("Директория отсутствует, будет создана автоматически: {}".format(path))
            if "." in path:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                file = open(path, "w+")
                file.close()
            else:
                os.makedirs(path, exist_ok=True)
            logger.print_debug_log("Директория создана: {}".format(path))
        else:
            logger.print_debug_log("Директория существует: {}".format(path))

    # Проверка наличия директорий обмена
    for key in config["DirectoriesSettings"]["SettingExchangeDirectories"].keys():
        check_dir_exist(config["DirectoriesSettings"]["SettingExchangeDirectories"][key])
    
    # Проверка наличия директорий для информационных сообщений
    if SEND_INFO_FILES is True:
        for key in config["DirectoriesSettings"]["SettingDirectoriesForInfoMsg"].keys():
            check_dir_exist(config["DirectoriesSettings"]["SettingDirectoriesForInfoMsg"][key])        
    
    # Проверка наличия директорий для резервного копирования
    for key in config["DirectoriesSettings"]["SettingDirectoriesForBackups"].keys():
        check_dir_exist(config["DirectoriesSettings"]["SettingDirectoriesForBackups"][key])
    
    # Проверка наличия временных директорий
    for key, value in config["DirectoriesSettings"]["SettingTmpDirectories"].items():
        if isinstance(value, dict):
            ...
        else:
            if SEND_AUTO_RESPONSE is False and "Acknowledgment" in key:
                ...
            else:
                check_dir_exist(config["DirectoriesSettings"]["SettingTmpDirectories"][key])