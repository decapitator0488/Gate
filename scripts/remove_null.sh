#!/bin/bash

src_dir="/GateApp/share/NFS/OUT"  # Директория с папками
backup_dir="/usr/lib/GateApp/backup/out"   # Директория с файлами для проверки

# Перебираем все папки в src_dir
for dir in "$src_dir"/*; do
    # Проверяем, является ли это директорией
    if [ -d "$dir" ]; then
        # Проверяем, пустая ли директория
        if [ -z "$(ls -A "$dir")" ]; then
            echo "Папка '$dir' пуста."

            # Получаем имя папки (basename)
            dir_name=$(basename "$dir")

            # Проверяем наличие файла в backup_dir
            if [ -f "$backup_dir/$dir_name" ]; then
                echo "Файл '$dir_name' найден в '$backup_dir'. Удаляем пустую папку '$dir'..."
                rmdir "$dir"  # Удаляем пустую папку из исходной директории
            else
                echo "Файл '$dir_name' не найден в '$backup_dir'."
            fi
        else
            echo "Папка '$dir' не пуста."
        fi
    fi
done

echo "Скрипт завершен."