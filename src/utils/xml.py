from sys import exit
import xml.etree.ElementTree as ET
from modules.logger import Logger

logger = Logger()

def parse_xml(path: str):
    """Функция для чтения XML файла и обработки ошибок"""
    try:
        return ET.parse(path)
    except Exception as e:
        logger.print_error_log("Ошибка чтения xml файла {}. {}".format(path, e))
        return None

def get_tag_value(path:str, tag: str):
    """Функция получения значения тега XML файла
    
    Args:
        path (str): Путь к XML файлу
        tag (str): Имя тега, значение которого хотим получить
    
    Returns:
        str or None: Значение тега в нижнем регистре или None, если не найдено
    """
    tree = parse_xml(path)
    if tree is None:
        return None
        
    root = tree.getroot() 
    
    for elem in root.iter():
        if elem.tag == tag:  # Проверка на совпадение тега
            return elem.text.lower() if elem.text else None

    return None

def get_tag_attrib_value(path: str, tag: str, attrib: str):
    """Функция получения значения атрибута в теге XML файла
    
    Args:
        path (str): Путь к XML файлу
        tag (str): Имя тега, значение которого хотим получить
        attrib (str): Имя атрибута, значение которого хотим получить
    
    Returns:
        str or None: Значение атрибута или None, если не найдено
    """
    tree = parse_xml(path)
    if tree is None:
        return None

    root = tree.getroot()

    for elem in root.iter():
        if elem.tag == tag:  # Проверка на совпадение тега
            return elem.attrib.get(attrib)  # Используем get для получения значения атрибута

    return None