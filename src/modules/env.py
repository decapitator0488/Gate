import os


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