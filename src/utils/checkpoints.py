import json
import os

info_pkg_dir = '/usr/lib/GateApp/tmp/InfoFiles'
extension = '.json'

def init_status_file(pkg_name: str):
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


def add_status(key: str, status: bool, pkg_name):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
    
    with open(path_to_json_file, encoding="utf-8") as f:
        state_pkg = json.load(f)
    
    state_pkg[key] = status
    
    with open(path_to_json_file, "w", encoding="utf-8") as f:
        json.dump(state_pkg, f)


def get_status(key: str, pkg_name: str):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)

    with open(path_to_json_file, encoding="utf-8") as f:
        state_pkg = json.load(f)
 
    value = state_pkg[key]
    
    return value
    
    