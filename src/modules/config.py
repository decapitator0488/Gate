import json
import os


class Configuration():
    def __init__(self,
                 path_to_config_file: str,
                 path_to_base_config_file: str):
        self.path_to_conf = path_to_config_file
        self.path_to_base_conf = path_to_base_config_file
    
    def __integrity_check(self, config: dict, base_config: dict):
        for key in base_config.keys():
            if key not in config:
                config[key] = base_config[key]
            else:
                if isinstance(config[key], dict) and isinstance(base_config[key], dict):
                    self.__integrity_check(config[key], base_config[key])
                elif config[key] == "":
                    config[key] = base_config[key]
    
    def load_config(self) -> dict:
        try:
            with open(self.path_to_conf) as config_file:
                config = json.load(config_file)
            with open(self.path_to_conf) as base_config_file:
                base_config = json.load(base_config_file)
        except Exception as e:
            print(e)
            exit()
        else:
            self.__integrity_check(config, base_config)
            return config


class VerifySettings():
    """
    """
    def validation_paths(config: dict, default_config: dict) -> dict:
        """Функция проверки корректных путей в файле конфигурации

        Args:
            config (dict): Конфигурация из файла
            default_config (dict): Базовая конфигурация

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
            if os.path.isabs(path) is False:
                print_debug_log("Заданный в файле конфигурации путь {} не может быть создан, будет использовано стандартный".format(path))
                return False
            else:
                print_debug_log("Путь ликвидный {}".format(path))
                return True
        
        
        for key, value in config.items():
            if isinstance(value, dict):
                validation_paths(config[key], default_config[key])
            else:
                if "Path" in key:
                    print_debug_log(key)
                    if validation_path(config[key]) is False:
                        config[key] = default_config[key]
        


PATH_TO_BASE_DIRS_SETTINGS_CONFIG = os.path.join('etc', 'GateApp', 'base_dirs_setting.json')
PATH_TO_BASE_FUNC_SETTINGS_CONFIG = os.path.join('etc', 'GateApp', 'base_func_setting.json')
DIRS_CONFIG_FILE_NAME = 'dirs_config.json'
FUNC_CONFIG_FILE_NAME = 'func_config.json'

core_dir = (os.path.abspath(os.curdir))
path_to_dirs_conf = os.path.join(core_dir, DIRS_CONFIG_FILE_NAME)
path_to_func_conf = os.path.join(core_dir, FUNC_CONFIG_FILE_NAME)

dc = Configuration(path_to_dirs_conf, PATH_TO_BASE_DIRS_SETTINGS_CONFIG)
fc = Configuration(path_to_func_conf, PATH_TO_BASE_FUNC_SETTINGS_CONFIG)

dirs_config = dc.load_config()
func_config = fc.load_config()

