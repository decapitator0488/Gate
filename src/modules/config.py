import json
import os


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
            with open(path_to_config_file) as config_file:
                config = json.load(config_file)
        except Exception as e:
            print('Ошибка при чтении файла конфигурации. Путь {}. Ошибка {}'.format(path_to_config_file, e))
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
                    config[key] = base_config[key]