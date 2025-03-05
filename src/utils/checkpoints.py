import json
import os

info_pkg_dir = '/usr/lib/GateApp/tmp/InfoFiles'
extension = '.json'

# Кэш для информации о пакетах
pkg_cache = {}

def init_info_file(pkg_name: str):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
    
    if not os.path.exists(path_to_json_file):
        data = {
            "Accept": True,
            "AcceptTime": None,
            "Backup": None,
            
            "Checks": {
                "Content": None,
                "Zip": None,
                "WhiteList": None,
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
                "Dsp": None
            },
            
            "SendReady": None,
            "Send": None,
            "SendTime": None
        }
        
        with open(path_to_json_file, "w", encoding="utf-8") as f:
            json.dump(data, f)

def load_pkg_info(pkg_name: str):
    if pkg_name not in pkg_cache:
        json_file_name = pkg_name + extension
        path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
        
        with open(path_to_json_file, encoding="utf-8") as f:
            pkg_cache[pkg_name] = json.load(f)
    
    return pkg_cache[pkg_name]

def update_value(key: str, value: str, pkg_name: str):
    pkg_info = load_pkg_info(pkg_name)

    def recursive_update(d):
        if key in d:
            d[key] = value
            return True
        for k, v in d.items():
            if isinstance(v, dict) and recursive_update(v):
                return True
        return False

    recursive_update(pkg_info)
    save_pkg_info(pkg_name)

def save_pkg_info(pkg_name: str):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
    
    with open(path_to_json_file, "w", encoding="utf-8") as f:
        json.dump(pkg_cache[pkg_name], f)

def get_value(key: str, pkg_name: str):
    pkg_info = load_pkg_info(pkg_name)

    def recursive_get(d):
        if key in d:
            return d[key]
        for k, v in d.items():
            if isinstance(v, dict):
                result = recursive_get(v)
                if result is not None:
                    return result
        return None

    return recursive_get(pkg_info)