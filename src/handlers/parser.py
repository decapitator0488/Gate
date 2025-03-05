import os

from utils.xml import get_tag_value, get_tag_attrib_value
from utils.checkpoints import get_value

class XmlParser:
    def __init__(self, path_to_pkg: str):
        self.path_to_pkg = path_to_pkg
    
    
    def __get_document_xml_file(self):
        for file in os.listdir(self.path_to_pkg):
            if file.endswith('.xml'):
                return os.path.join(self.path_to_pkg, file)
    
    def __get_passport_xml_file(self):
        zip_status = get_value('Zip', os.path.basename(self.path_to_pkg))
        
        
    def start(self):
        # Получение данных из пакета
        for file in os.listdir(self.path_to_pkg):
            if file.endswith('.xml'):
                path_to_xml_file = os.path.join(self.path_to_pkg, file)
        
                pkg_version = get_tag_attrib_value(path_to_xml_file, 'communication', 'version')
                pkg_type = get_tag_attrib_value(path_to_xml_file, 'header', 'type')
                source_uid_organization = get_tag_value(path_to_xml_file, 'organization')