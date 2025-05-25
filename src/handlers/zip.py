import os
import glob

from utils.archiver import zip_extract

from modules.config import Logger


logger = Logger()

class ZipChecker:
    total_extractions = 0
    
    def __init__(self, path_to_pkg: str):
        self.path_to_pkg = path_to_pkg
    
    def check(self):
        found_archives = []
        
        found_archives.extend(glob.glob(os.path.join(self.path_to_pkg, "*.zip")))
        if bool(found_archives) is False: return None
        
        for file in os.listdir(self.path_to_pkg):
            if file.endswith('.zip'):
                zip_file_path = os.path.join(self.path_to_pkg, file)
                target_folder = os.path.join(self.path_to_pkg, os.path.splitext(file)[0])
                os.makedirs(target_folder, exist_ok=True)
                if zip_extract(zip_file_path, target_folder) is False:
                    return False
                else:
                    return True