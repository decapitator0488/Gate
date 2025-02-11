import os
import time
import glob

def get_pkgs_list(path: str) -> list:
    """Функция для получения списка путей до найденных в директориях обмена валидных для обработки пакетов МЭДО

    Args:
        path (str): Путь до директории поиска пакетов МЭДО

    Returns:
        list: Список содержащий пути до пакетов пакетов
    """
    paths_to_pkgs_list = []
    
    # Проверяем существует ли директория для поиска пакетов
    # Если директории нет возвращаем пустой список
    if os.path.exists(path) is False:
        return paths_to_pkgs_list
    
    # Проверяем наличие пакетов в директории поиска
    if os.listdir(path) == []:
        return paths_to_pkgs_list
    
    # Получаем список всех пакетов из директории и сортируем его по именам
    paths_to_pkgs_list = [os.path.join(path, pkg_name) for pkg_name in os.listdir(path)]
    paths_to_pkgs_list.sort()
    
    return paths_to_pkgs_list
    