import os

from utils.var import DSP_MARKS, CREATE_NULL_FILES
from utils.uid import select_all_uid_dsp_pkg
from utils.archiver import create_zip_in_pkg

from modules.logger import Logger
from modules.fs import FileSystem


logger = Logger()
fs = FileSystem()

class DspHandler:
    def __init__(self, path_to_pkg: str):
        self.path_to_pkg = path_to_pkg
        self.pkg_name = os.path.basename(path_to_pkg)
    
    def check_dsp_mark_in_container_or_document(self, classification_tag: str) -> bool:
        if classification_tag is None:
            return False
        
        for mark in DSP_MARKS:
            if classification_tag.lower() == str(mark).lower():
                return True
        
        return False
    
    def check_dsp_mark_in_acknowledgment_or_notifications(self, uid: str) -> bool:
        dsp_uid_list = select_all_uid_dsp_pkg()
        if uid in dsp_uid_list:
            return True
        else:
            return False
    
    def clean_dsp_content(self):
        for root, _, files in os.walk(self.path_to_pkg):
            for file in files:
                path_to_file_in_pkg = os.path.join(self.path_to_pkg, file)
                if path_to_file_in_pkg.endswith('.zip'):
                    fs.rm(path_to_file_in_pkg)
        
        for root, _, files in os.walk(self.path_to_pkg):
            for file in files:
                path_to_file_in_pkg = os.path.join(root, file)
                if os.path.isfile(path_to_file_in_pkg):
                    if not (path_to_file_in_pkg.endswith('.xml') or path_to_file_in_pkg.endswith('.ltr')):
                        os.remove(path_to_file_in_pkg)
                        if CREATE_NULL_FILES is True:
                            open(path_to_file_in_pkg, "w").close()
        
        create_zip_in_pkg(self.path_to_pkg)