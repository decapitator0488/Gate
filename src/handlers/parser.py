import os
import xml.etree.ElementTree as ET

from modules.logger import Logger
from modules.dsp import DspHandler
from modules.checkpoints import CheckPoints
from utils.var import *


logger = Logger()

class XmlDataParser:
    def __init__(self, path_to_pkg: str):
        self.path_to_pkg = path_to_pkg
    
    def __get_document_xml_file(self):
        return next(
            (os.path.join(self.path_to_pkg, file) for file in os.listdir(self.path_to_pkg) if file.endswith('.xml')),
            None
        )
    
    def __get_passport_xml_file(self):
        return next(
        (
            os.path.join(self.path_to_pkg, folder, xml_file) 
            for folder in os.listdir(self.path_to_pkg) 
            if os.path.isdir(os.path.join(self.path_to_pkg, folder)) 
            for xml_file in os.listdir(os.path.join(self.path_to_pkg, folder)) 
            if xml_file.endswith('.xml')
        ),
        None
    )
    
    def __read_xml_file(self, path: str):
        """Функция для чтения XML файла и обработки ошибок"""
        try:
            return ET.parse(path)
        except Exception as e:
            logger.print_error_log("Ошибка чтения xml файла {}. {}".format(path, e))
            return None

    def __get_tag_value(self, xml_tree: ET.ElementTree, tag: str):
        """Функция получения значения тега XML файла
        
        Args:
            path (str): Путь к XML файлу
            tag (str): Имя тега, значение которого хотим получить
        
        Returns:
            str or None: Значение тега в нижнем регистре или None, если не найдено
        """
        if xml_tree is None:
            return None
            
        root = xml_tree.getroot()
        
        for elem in root.iter():
            if tag in elem.tag:
                return elem.text

    def __get_tag_attrib_value(self, xml_tree: ET.ElementTree, tag: str, attrib: str):
        """Функция получения значения атрибута в теге XML файла
        
        Args:
            path (str): Путь к XML файлу
            tag (str): Имя тега, значение которого хотим получить
            attrib (str): Имя атрибута, значение которого хотим получить
        
        Returns:
            str or None: Значение атрибута или None, если не найдено
        """
        if xml_tree is None:
            return None

        root = xml_tree.getroot()
        
        for elem in root.iter():
            if tag in elem.tag:
                for item_name, value in elem.attrib.items():
                    if attrib in item_name:
                        return value

        return None      
     
    def start(self):
        check_points = CheckPoints(self.path_to_pkg)
        dsp_handler = DspHandler(self.path_to_pkg)
        
        pkg_type = None
        pkg_version = None
        source_uid_organization = None
        source_name_organization = None
        uid_pkg = None
        uid_doc_in_pkg = None
        uid_owner_pkg = None
        doc_number = None
        classification_tag = None
        dsp_status = None
        
        path_to_document_xml_file = self.__get_document_xml_file()
        xml_document_tree = self.__read_xml_file(path_to_document_xml_file)
        
        # Получаем тип пакета
        pkg_type = self.__get_tag_attrib_value(xml_document_tree, 'header', 'type')
        # Получаем версию пакета
        pkg_version = self.__get_tag_attrib_value(xml_document_tree, 'communication', 'version')
        # Получаем UID организации отправившую пакет
        source_uid_organization = self.__get_tag_attrib_value(xml_document_tree, 'source', 'uid')
        # Получаем название организации отправившую пакет
        source_name_organization = self.__get_tag_value(xml_document_tree, 'organization')
        # Получаем UID пакета
        uid_pkg = self.__get_tag_attrib_value(xml_document_tree, 'header', 'uid')
        
        # Проверяем результат распаковки архива в сообщении
        zip_check_result = check_points.get_value('Zip')
        # Получаем UID документа в пакете при его наличии
        if zip_check_result is True:
            path_to_passport_xml_file = self.__get_passport_xml_file()
            xml_passport_tree = self.__read_xml_file(path_to_passport_xml_file)
                
            uid_doc_in_pkg = self.__get_tag_attrib_value(xml_passport_tree, 'container', 'uid')
        elif zip_check_result is None:
            if pkg_type == DOCUMENT or (pkg_type == CONTAINER and pkg_version == '2.7'):
                uid_doc_in_pkg = self.__get_tag_attrib_value(xml_document_tree, 'document', 'uid')
            else:
                uid_doc_in_pkg = None
        else:
            uid_doc_in_pkg = None
        
        # Получаем UID головного пакета, если сам пакет является Квитанцией(acknowledgment) ил Уведомлением(notification)
        if pkg_type == ACKNOWLEDGMENT:
            uid_owner_pkg = self.__get_tag_attrib_value(xml_document_tree, 'acknowledgment', 'uid')
        elif pkg_type == NOTIFICATIONS:
            uid_owner_pkg = self.__get_tag_attrib_value(xml_document_tree, 'notification', 'uid')
        else:
            uid_owner_pkg = None
        
        # Получаем номер документа для пактов типа Документ или Контейнер
        if pkg_type == DOCUMENT or pkg_type == CONTAINER:
            if zip_check_result is True:
                doc_number = self.__get_tag_value(xml_passport_tree, 'number')
            elif zip_check_result is None:
                if pkg_type == DOCUMENT or (pkg_type == CONTAINER and pkg_version == '2.7'):
                    doc_number = self.__get_tag_value(xml_document_tree, 'number')
                else:
                    doc_number = None
            else:
                doc_number = None
        
        # Проверяем метку ДСП для пакетов типа Документ или Контейнер
        if pkg_type == DOCUMENT or pkg_type == CONTAINER:
            if zip_check_result is True:
                classification_tag = self.__get_tag_value(xml_passport_tree, 'classification')
            elif zip_check_result is None:
                if pkg_type == DOCUMENT or (pkg_type == CONTAINER and pkg_version == '2.7'):
                    classification_tag = self.__get_tag_value(xml_document_tree, 'classification')
                else:
                    classification_tag = None
            else:
                classification_tag = None
        
        # Проверка гриф информации в пакете
        if pkg_type == DOCUMENT or pkg_type == CONTAINER:
            dsp_status = dsp_handler.check_dsp_mark_in_container_or_document(classification_tag)
        elif pkg_type == ACKNOWLEDGMENT or pkg_type == NOTIFICATIONS:
            dsp_status = dsp_handler.check_dsp_mark_in_acknowledgment_or_notifications(uid_owner_pkg)
               
        check_points.set_value('Name', os.path.basename(self.path_to_pkg))
        check_points.set_value('Type', pkg_type)
        check_points.set_value('Version', pkg_version)
        check_points.set_value('UidOrganization',source_uid_organization)
        check_points.set_value('Organization', source_name_organization)
        check_points.set_value('UidPkg', uid_pkg)
        check_points.set_value('UidDocInPkg', uid_doc_in_pkg)
        check_points.set_value('OwnerPkg', uid_owner_pkg)
        check_points.set_value('DocNumber', doc_number)
        check_points.set_value('Classification', classification_tag)
        check_points.set_value('Dsp', dsp_status)
        check_points.save_info_file()
        