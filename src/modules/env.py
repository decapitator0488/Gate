import os
from utils.constants import verify_dirs_config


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
            print_debug_log("Директория отсутствует, будет создана автоматически: {}".format(path))
            if "." in path:
                os.makedirs(os.path.dirname(path), exist_ok=True)
                file = open(path, "w+")
                file.close()
            else:
                os.makedirs(path, exist_ok=True)
            print_debug_log("Директория создана: {}".format(path))
        else:
            print_debug_log("Директория существует: {}".format(path))

    # Проверка наличия директорий обмена
    for key in verify_dirs_config["DirectorySettings"]["SettingExchangeDirectories"].keys():
        check_dir_exist(verify_dirs_config["DirectorySettings"]["SettingExchangeDirectories"][key])
    
    # Проверка наличия директорий для информационных сообщений
    if use_info_msg is True:
        for key in verify_dirs_config["DirectorySettings"]["SettingDirectoriesForInfoMsg"].keys():
            check_dir_exist(verify_dirs_config["DirectorySettings"]["SettingDirectoriesForInfoMsg"][key])        
    
    # Проверка наличия директорий для резервного копирования
    for key in verify_dirs_config["DirectorySettings"]["SettingDirectoriesForBackups"].keys():
        check_dir_exist(verify_dirs_config["DirectorySettings"]["SettingDirectoriesForBackups"][key])
    
    # Проверка наличия временных директорий
    for key, value in verify_dirs_config["DirectorySettings"]["SettingTmpDirectories"].items():
        if isinstance(value, dict):
            ...
        else:
            if use_auto_response is False and "Acknowledgment" in key:
                ...
            else:
                check_dir_exist(verify_dirs_config["DirectorySettings"]["SettingTmpDirectories"][key])