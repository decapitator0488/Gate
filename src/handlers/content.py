import os
import configparser

from modules.config import Logger


logger = Logger(log_file='processing.log')

class ContentChecker:
    def __init__(self, path_to_pkg: str):
        self.path_to_pkg = path_to_pkg
    
    def find_srv_file(self, path_to_pkg: str):
        for file in os.listdir(path_to_pkg):
            if file.endswith('.ini') or file.endswith('.ltr'): return os.path.join(path_to_pkg, file)
        
        return None
    
    def get_encoding(self, path_to_srv_file: str):
        def read_file_with_encoding(path_to_srv_file, encoding):
            try:
                with open(path_to_srv_file, 'r', encoding=encoding) as f:
                    return f.read()
            except (UnicodeDecodeError, FileNotFoundError):
                return None
            
        encoding_list = ["utf-8", "windows-1251", "cp866"]
        
        for encoding in encoding_list:
            content = read_file_with_encoding(path_to_srv_file, encoding)
            if content is not None:
                return encoding
            
        return None
    
    def get_find_files_list(self, path_to_pkg: str):
        find_files = []
        
        for file in os.listdir(path_to_pkg):
            if not file.endswith('.ini') and not file.endswith('.ltr'):
                find_files.append(str(file))

        return find_files
        
    def get_declared_file_list(self, path_to_pkg: str):
        declared_files = []
        
        path_to_crv_file = self.find_srv_file(path_to_pkg)
        if path_to_crv_file is None:
            return declared_files
        
        file_encoding = self.get_encoding(path_to_crv_file)
        if file_encoding is None:
            return declared_files
        
        ltr_ini_file = configparser.ConfigParser(allow_no_value=True)
        ltr_ini_file.read(path_to_crv_file, encoding=file_encoding)
        for selection in ltr_ini_file.sections():
            if selection == "ФАЙЛЫ":
                for declared_file in ltr_ini_file["ФАЙЛЫ"].items():
                    declared_files.append(str(declared_file[1]))
            elif selection == "ТЕКСТ":
                for declared_file in ltr_ini_file["ТЕКСТ"].items():
                    declared_files.append(str(declared_file[1]))
                    
        declared_files_clean = list(dict.fromkeys(declared_files))

        return declared_files_clean
         
    def check(self):
        find_file_list = self.get_find_files_list(self.path_to_pkg)
        find_file_list_sorted = sorted(find_file_list)
        
        try:
            declared_files_list = self.get_declared_file_list(self.path_to_pkg)
        except Exception as e:
            logger.print_error_log('Ошибка получения списка заявленных файлов в сообщении {}. {}'.format(os.path.basename(self.path_to_pkg), e))
            return False
        
        declared_files_list_sorted = sorted(declared_files_list)
        
        logger.print_info_log(f'Найденные файлы в сообщении {os.path.basename(self.path_to_pkg)} - {find_file_list_sorted}')
        logger.print_info_log(f'Заявленные файлы в сообщении {os.path.basename(self.path_to_pkg)} - {declared_files_list_sorted}')
        
        if find_file_list_sorted != declared_files_list_sorted:
            return False
        else:
            return True