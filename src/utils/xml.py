from sys import exit
import xml.etree.ElementTree as ET

from modules.logger import Logger


logger = Logger()

def get_tag_value(path:str, tag: str):
    """Функция получения значения Тега xml файла
    
    Args:
        tag (str): Имя тэга, значение которого хотим получить
    """
    try:
        tree = ET.parse(path)
    except Exception as e:
        logger.print_error_log("Ошибка чтения xml файла {}. {}".format(path, e))
        return False
        
    root = tree.getroot() 
    
    for elem in root.iter():
        if tag in elem.tag:
            return elem.text.lower()


def get_tag_attrib_value(path:str,
                         tag: str,
                         attrib: str):
    """Функция получения значения атрибута в Теге xml Файла
    
    Args:
        tag (str): Имя тэга, значение которого хотим получить
        attrib (str): Имя атрибута в Тэге значение которого мы хотим получить
    """
    try:
        tree = ET.parse(path)
    except Exception as e:
        logger.print_error_log("Ошибка чтения xml файла {}. {}".format(path, e))
        return False
    
    root = tree.getroot()
    
    for elem in root.iter():
        if tag in elem.tag:
            for item_name, value in elem.attrib.items():
                if attrib in item_name:
                    return value