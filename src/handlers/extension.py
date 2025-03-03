import os
from utils.var import WHITE_LIST_EXTENSION


class ExtensionChecker:
    def __init__(self, path_to_pkg: str):
        self.path_to_pkg = path_to_pkg
    
    def check(self):
        for _, _, files in os.walk(self.path_to_pkg):
            for file in files:
                file_extension = str(os.path.splitext(file)[1]).lower()
                if file_extension not in WHITE_LIST_EXTENSION:
                    return False
        return True