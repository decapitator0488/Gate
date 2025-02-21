import os

from modules.config import Configuration, VerifySettings

core_dir = (os.path.abspath(os.curdir)) # Путь до корневой директории программы

PATH_TO_BASE_DIRS_SETTINGS_CONFIG = os.path.join('etc', 'GateApp', 'base_dirs_setting.json') # Путь до базового файла конфигурации путей
PATH_TO_BASE_FUNC_SETTINGS_CONFIG = os.path.join('etc', 'GateApp', 'base_func_setting.json') # Путь до базового файла функциональной конфигурации
DIRS_CONFIG_FILE_NAME = 'dirs_config.json' # Имя файла конфигурации путей
FUNC_CONFIG_FILE_NAME = 'func_config.json' # Имя файла функциональной конфигурации


path_to_dirs_conf = os.path.join(core_dir, DIRS_CONFIG_FILE_NAME)
path_to_func_conf = os.path.join(core_dir, FUNC_CONFIG_FILE_NAME)

dc = Configuration(path_to_dirs_conf, PATH_TO_BASE_DIRS_SETTINGS_CONFIG) # Экземпляр класса для работы с конфигурацией путей
fc = Configuration(path_to_func_conf, PATH_TO_BASE_FUNC_SETTINGS_CONFIG) # Экземпляр класса для работы с функциональной конфигурацией

# Загружаем целостные конфигурации программы
dirs_config = dc.load_config()
func_config = fc.load_config()

# Проводим валидацию конфигурации путей
vs = VerifySettings()
verify_dirs_config = vs.validation_paths(dirs_config, Configuration.get_config(PATH_TO_BASE_DIRS_SETTINGS_CONFIG))

# Назначаем константы
# Директории обмена
MEDO_IN = verify_dirs_config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirInMedo']
MEDO_OUT = verify_dirs_config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirOutMedo']
SED_IN = verify_dirs_config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirInServerSed']
SED_OUT = verify_dirs_config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirOutServerSed']
DSP_IN = verify_dirs_config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirInArmDsp']
DSP_OUT = verify_dirs_config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirOutArmDsp']
# Директории для информационных файлов
SED_INFO_FILES_IN = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForInfoMsg']['PathToDirForInfoFilesInServerSed']
SED_INFO_FILES_OUT = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForInfoMsg']['PathToDirForInfoFilesOutServerSed']
DSP_INFO_FILES_IN = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForInfoMsg']['PathToDirForInfoFilesInArmDsp']
DSP_INFO_FILES_OUT = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForInfoMsg']['PathToDirForInfoFilesOutArmDsp']
# Директории для резервного копирования
BACKUP_IN = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForAllBackupsInPkg']
BACKUP_OUT = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForAllBackupsOutPkg']

BLOCKED_BLACK_LIST = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerBlackList']
BLOCKED_DUMP = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerDump']
BLOCKED_HASH = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilterHash']
BLOCKED_VIRUS = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilterVirus']
BLOCKED_CONTENT = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerContent']
BLOCKED_WHITE_LIST = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerWhiteList']
BLOCKED_ZIP = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerZip']
BLOCKED_DSP = verify_dirs_config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerDsp']
# Директории для временного хранения файлов
EXTERNAL_MEDO = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['SettingDirectoriesForExternalProcessing']['PathToDirForExternalProcessingFromMedo']
EXTERNAL_SED = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['SettingDirectoriesForExternalProcessing']['PathToDirForExternalProcessingFromServerSed']
EXTERNAL_DSP = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['SettingDirectoriesForExternalProcessing']['PathToDirForExternalProcessingFromArmDsp']

CREATE_INFO_FILES = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToDirCreateInfoFiles']
CREATE_ACKNOWLEDGMENT = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToDirCreateAcknowledgment']
ZIP_UNPACK = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirUnpackZipFiles']
TMP_MEDO = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirHandlerMsgFromMedo']
TMP_SED = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirHandlerPkgFromServerSed']
TMP_DSP = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirHandlerPkgFromArmDsp']
STORAGE_PKG = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirStoragePkgForServerSed']
STORAGE_INFO_FILES_IN = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirStorageInfoFilesForServerSed']
STORAGE_INFO_FILES_OUT = verify_dirs_config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirStorageInfoFilesFromServerSed']    