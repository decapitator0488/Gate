import json
import os
from modules.logger import Logger


logger = Logger()

class Configuration():
    def __init__(self,
                 path_to_config_file: str,
                 path_to_base_config_file: str):
        self.path_to_conf = path_to_config_file
        self.path_to_base_conf = path_to_base_config_file
    
    
    def __integrity_check(self, config: dict, base_config: dict) -> dict:
        for key in base_config.keys():
            if key not in config:
                config[key] = base_config[key]
            else:
                if isinstance(config[key], dict) and isinstance(base_config[key], dict):
                    self.__integrity_check(config[key], base_config[key])
                elif config[key] == "":
                    config[key] = base_config[key]
    
    
    @staticmethod
    def get_config(path_to_config_file: str) -> dict:
        try:
            with open(path_to_config_file, encoding='utf-8') as config_file:
                config = json.load(config_file)
        except Exception as e:
            logger.print_error_log('Ошибка при чтении файла конфигурации. Путь {}. Ошибка {}'.format(path_to_config_file, e))
            exit()
        else:
            return config
    
    
    def load_config(self) -> dict:
        config = self.get_config(self.path_to_conf)
        base_config = self.get_config(self.path_to_base_conf)
        
        self.__integrity_check(config, base_config)
        return config


class VerifySettings():
    def validation_paths(self, config: dict, base_config: dict) -> dict:
        """Функция проверки корректных путей в файле конфигурации

        Args:
            config (dict): Конфигурация из файла
            base_config (dict): Базовая конфигурация

        Returns:
            dict: Конфигурация с верифицированными путями
        """
        def validation_path(path: str) -> bool:
            """Функция проверки корректного пути в файле конфигурации

            Args:
                path (str): Путь из файла конфигурации
                
            Returns:
                dict: Конфигурация с валидными целочисленными значениями 
            """
            if os.path.isabs(path) is False: return False
            else: return True
        
        
        for key, value in config.items():
            if isinstance(value, dict):
                self.validation_paths(config[key], base_config[key])
            else:
                if validation_path(config[key]) is False:
                    logger.print_debug_log('Заданно некорректное значение для параметра {}. Будет использовано базовое {}'.format(key, base_config[key]))
                    config[key] = base_config[key]
        
        return config


logger.print_debug_log('[Загрузка конфигурации программы...]')
core_dir = (os.path.abspath(os.curdir)) # Путь до корневой директории программы

PATH_TO_BASE_DIRS_SETTINGS_CONFIG = os.path.join('/etc', 'GateApp', 'base_dirs_config.json') # Путь до базового файла конфигурации путей
PATH_TO_BASE_FUNC_SETTINGS_CONFIG = os.path.join('/etc', 'GateApp', 'base_func_config.json') # Путь до базового файла функциональной конфигурации
DIRS_CONFIG_FILE_NAME = 'dirs_config.json' # Имя файла конфигурации путей
FUNC_CONFIG_FILE_NAME = 'func_config.json' # Имя файла функциональной конфигурации


path_to_dirs_conf = os.path.join(core_dir, DIRS_CONFIG_FILE_NAME)
path_to_func_conf = os.path.join(core_dir, FUNC_CONFIG_FILE_NAME)

dc = Configuration(path_to_dirs_conf, PATH_TO_BASE_DIRS_SETTINGS_CONFIG) # Экземпляр класса для работы с конфигурацией путей
fc = Configuration(path_to_func_conf, PATH_TO_BASE_FUNC_SETTINGS_CONFIG) # Экземпляр класса для работы с функциональной конфигурацией

# Загружаем целостные конфигурации программы
downloaded_dirs_config = dc.load_config()
downloaded_func_config = fc.load_config()

# Проводим валидацию конфигурации путей
vs = VerifySettings()
verify_dirs_config = vs.validation_paths(downloaded_dirs_config, Configuration.get_config(PATH_TO_BASE_DIRS_SETTINGS_CONFIG))

config = {**verify_dirs_config, **downloaded_func_config}
logger.print_debug_log('[Конфигурация программы загружена...]')
logger.print_debug_log('Используемые параметры конфигурации {}'.format(config))