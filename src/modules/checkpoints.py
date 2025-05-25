import json
import os

info_pkg_dir = '/usr/lib/GateApp/tmp/InfoFiles'
extension = '.json'


class CheckPoints():   
    def __init__(self, path_to_pkg):
        self.path_to_pkg = path_to_pkg
        self.pkg_name = os.path.basename(self.path_to_pkg)
        self.path_to_json_file = os.path.join(info_pkg_dir, self.pkg_name + extension)
        
        if not os.path.exists(self.path_to_json_file):
            self.pkg_data = {
                "Accept": True,
                "AcceptTime": None,
                "Backup": None,
                
                "Checks": {
                    "Content": None,
                    "Zip": None,
                    "WhiteList": None,
                    "Dsp": None
                },
                
                "Data": {
                    "Name": None,
                    "Type": None,
                    "Version": None,
                    "UidOrganization": None,
                    "Organization": None,
                    "UidPkg": None,
                    "UidDocInPkg": None,
                    "OwnerPkg": None,
                    "DocNumber": None,
                    "Classification": None
                },
                
                "Send": None,
                "SendTime": None
            }
            
            with open(self.path_to_json_file, 'w', encoding='utf-8') as f:
                json.dump(self.pkg_data, f)
        else:
            with open(self.path_to_json_file, encoding="utf-8") as f:
                self.pkg_data = json.load(f)
    
    def get_value(self, target_key: str):
        def recursive_find(data: dict):
            for key, value in data.items():
                if key == target_key:
                    return data[key]
                if isinstance(value, dict):
                    result = recursive_find(value)
                    if result is not None:
                        return result
            return None
        
        return recursive_find(self.pkg_data)
    
    def set_value(self, target_key: str, new_value: str):
        def recursive_set(data: dict):
            for key, value in data.items():
                if key == target_key:
                    data[key] = new_value
                if isinstance(value, dict):
                    recursive_set(value)
        
        recursive_set(self.pkg_data)
    
    def save_info_file(self):
        with open(self.path_to_json_file, 'w', encoding='utf-8') as f:
            json.dump(self.pkg_data, f, ensure_ascii=False)