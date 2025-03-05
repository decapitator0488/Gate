import json
import os

info_pkg_dir = '/usr/lib/GateApp/tmp/InfoFiles'
extension = '.json'

# Кэш для статусов пакетов
status_cache = {}

def init_status_file(pkg_name: str):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
    if not os.path.exists(path_to_json_file):
        data = {
            "REPEAT": None,
            "BACKUP": None,
            "ZIP": None,
            "SEND_READY": False,
        }
        with open(path_to_json_file, "w", encoding="utf-8") as f:
            json.dump(data, f)

def load_status(pkg_name: str):
    if pkg_name not in status_cache:
        json_file_name = pkg_name + extension
        path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
        with open(path_to_json_file, encoding="utf-8") as f:
            status_cache[pkg_name] = json.load(f)
    return status_cache[pkg_name]

def save_status(pkg_name: str):
    json_file_name = pkg_name + extension
    path_to_json_file = os.path.join(info_pkg_dir, json_file_name)
    with open(path_to_json_file, "w", encoding="utf-8") as f:
        json.dump(status_cache[pkg_name], f)

def add_status(key: str, status: bool, pkg_name: str):
    state_pkg = load_status(pkg_name)
    state_pkg[key] = status
    save_status(pkg_name)

def get_status(key: str, pkg_name: str):
    state_pkg = load_status(pkg_name)
    return state_pkg.get(key)

# Пример использования
if __name__ == "__main__":
    pkg_name = "example_package"
    init_status_file(pkg_name)
    add_status("REPEAT", True, pkg_name)
    print(get_status("REPEAT", pkg_name))