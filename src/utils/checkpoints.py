import json
import os

info_pkg_dir = '/usr/lib/GateApp/tmp/InfoFiles'
extension = '.json'

def init_info_file(pkg_name: str):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
    if os.path.exists(path_to_json_file) is False:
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


def update_value(key: str, value: str, pkg_name: str):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
    
    with open(path_to_json_file, encoding="utf-8") as f:
        pkg_info = json.load(f)

    if key in pkg_info:
        pkg_info[key] = value
    else:
        for k, v in pkg_info.items():
            if isinstance(v, dict):
                update_value(v, key, value)


def get_value(key: str, pkg_name: str):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)

    with open(path_to_json_file, encoding="utf-8") as f:
        pkg_info = json.load(f)
 
    if key in pkg_info:
        return pkg_info[key]
    else:
        for k, v in pkg_info.items():
            if isinstance(v, dict):
                result = get_value(v, key)
                if result is not None:
                    return result
    return None
    
    