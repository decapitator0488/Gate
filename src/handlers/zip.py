import os
import zipfile
import glob

from modules.config import Logger

from utils.var import USE_NESTING_ZIP_FILTER


logger = Logger()

class ZipChecker:
    total_extractions = 0
    
    def __init__(self, path_to_pkg: str):
        self.path_to_pkg = path_to_pkg
        
    def zip_extract(self, path_to_zip_file: str, target_directory: str, nested_level=0):
        try:
            with zipfile.ZipFile(path_to_zip_file, 'r') as zip_ref:
                zip_ref.extractall(target_directory)
        except Exception as e:
            logger("Ошибка распаковки архива {} в сообщении {}. Ошибка: {}".format(path_to_zip_file, os.path.basename(self.path_to_pkg), e))
            return False
        else:
            if USE_NESTING_ZIP_FILTER is True:
                if self.total_extractions >= 16:
                    return False
            
                self.total_extractions += 1
                
                if nested_level <= 3:
                    for file in os.listdir(target_directory):
                        if file.endswith('.zip'):
                            nested_zip_path = os.path.join(target_directory, file)
                            nested_target_directory = os.path.join(target_directory, os.path.splitext(file)[0])
                            os.makedirs(nested_target_directory, exist_ok=True)
                            self.zip_extract(nested_zip_path, nested_target_directory, nested_level + 1)
                else:
                    return False
            else:
                return True
    
    def check(self):
        found_archives = []
        
        found_archives.extend(glob.glob(os.path.join(self.path_to_pkg, "*.zip")))
        if bool(found_archives) is False: return None
        
        for file in os.listdir(self.path_to_pkg):
            if file.endswith('.zip'):
                zip_file_path = os.path.join(self.path_to_pkg, file)
                target_folder = os.path.join(self.path_to_pkg, os.path.splitext(file)[0])
                os.makedirs(target_folder, exist_ok=True)
                if self.zip_extract(zip_file_path, target_folder) is False:
                    return False
                else:
                    return True