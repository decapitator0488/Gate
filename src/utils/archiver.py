import os
import shutil
import zipfile

from utils.var import USE_NESTING_ZIP_FILTER, MAX_ZIP, MAX_ZIP_NESTING

from modules.logger import Logger
from modules.fs import FileSystem


logger = Logger()
fs = FileSystem()

def create_zip_in_pkg(path_to_pkg: str):
    for file in os.listdir(path_to_pkg):
        path_to_file_in_pkg = os.path.join(path_to_pkg, file)
        if os.path.isdir(path_to_file_in_pkg):
            shutil.make_archive(path_to_file_in_pkg, "zip", path_to_file_in_pkg)
            fs.rm(path_to_file_in_pkg)

def zip_extract(path_to_zip_file: str, target_directory: str, nested_level=0, total_extractions=0):
    try:
        with zipfile.ZipFile(path_to_zip_file, 'r') as zip_ref:
            zip_ref.extractall(target_directory)
    except Exception as e:
        logger("Ошибка распаковки архива {}. Ошибка: [{}]".format(path_to_zip_file, e))
        return False
    else:
        if USE_NESTING_ZIP_FILTER is True:
            if total_extractions >= MAX_ZIP:
                return False
        
            total_extractions += 1
            
            if nested_level <= MAX_ZIP_NESTING:
                for file in os.listdir(target_directory):
                    if file.endswith('.zip'):
                        nested_zip_path = os.path.join(target_directory, file)
                        nested_target_directory = os.path.join(target_directory, os.path.splitext(file)[0])
                        os.makedirs(nested_target_directory, exist_ok=True)
                        zip_extract(nested_zip_path, nested_target_directory, nested_level + 1)
            else:
                return False
        else:
            return True