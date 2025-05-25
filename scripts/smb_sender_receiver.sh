#!/bin/bash

# Пути к директориям
path_to_find_dir="/GateApp/share/ServerSed/OutSed"
path_to_send_dir="/GateApp/local/ServerSed/OutSed"

# Функция копирования пакета
copy_pkg() {
    local src="$1"
    local dst="$2"
    local pkg_name
    pkg_name=$(basename "$src")
    
    echo "Имя копируемого пакета - $pkg_name"
    
    # Создаем целевую директорию
    new_dst="$dst/$pkg_name"
    mkdir -p "$new_dst"
    echo "Создана директория для копирования файла $new_dst"
    
    # Копируем файлы
    for file in "$src"/*; do
        filename=$(basename "$file")
        if [[ "$filename" == *.ltr || "$filename" == *.ini ]]; then
            cp -p "$file" "$new_dst/$filename"
            echo "Файл $filename скопирован в директорию $new_dst/$filename"
        else
            cp -p "$file" "$new_dst/$filename"
            echo "Файл $filename скопирован в директорию $new_dst/$filename"
        fi
    done
}

# Основной цикл
for path_to_find_pkg in "$path_to_find_dir"/*; do
    if [ -d "$path_to_find_pkg" ]; then
        echo "Перемещаем найденный пакет $path_to_find_pkg в локальную директорию $path_to_send_dir"
        copy_pkg "$path_to_find_pkg" "$path_to_send_dir"
        rm -rf "$path_to_find_pkg"
        echo "Перемещение пакета $path_to_find_pkg завершено"
    else
        echo "Файл $path_to_find_pkg не является пакетом МЭДО"
    fi
done