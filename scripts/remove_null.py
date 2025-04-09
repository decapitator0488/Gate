import os 

src_dir = '/GateApp/share/Medo/IN'  # Директория с папками
backup_dir = '/usr/lib/GateApp/backup/in'   # Директория с файлами для проверки

for file in os.listdir(src_dir):
    path_to_file = os.path.join(src_dir, file)
    if not os.listdir(path_to_file):
        print(f'файл {file} - пустой')
        path_to_file_in_backup = os.path.join(backup_dir, file)
        if os.path.exists(path_to_file_in_backup):
            print(f'файл {file} - есть в бэкапе')
            os.rmdir(path_to_file)
            print(f'файл {file} - удален')

print('Скрипт завершен')
            