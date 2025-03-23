from modules.config import config

""" <------------Назначаем константы------------> """
# Директории обмена
MEDO_IN = config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirInMedo']
MEDO_OUT = config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirOutMedo']
SED_IN = config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirInServerSed']
SED_OUT = config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirOutServerSed']
DSP_IN = config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirInArmDsp']
DSP_OUT = config['DirectoriesSettings']['SettingExchangeDirectories']['PathToDirOutArmDsp']
# Директории для информационных файлов
SED_INFO_FILES_IN = config['DirectoriesSettings']['SettingDirectoriesForInfoMsg']['PathToDirForInfoFilesInServerSed']
SED_INFO_FILES_OUT = config['DirectoriesSettings']['SettingDirectoriesForInfoMsg']['PathToDirForInfoFilesOutServerSed']
DSP_INFO_FILES_IN = config['DirectoriesSettings']['SettingDirectoriesForInfoMsg']['PathToDirForInfoFilesInArmDsp']
DSP_INFO_FILES_OUT = config['DirectoriesSettings']['SettingDirectoriesForInfoMsg']['PathToDirForInfoFilesOutArmDsp']
# Директории для резервного копирования
BACKUP_IN = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForAllBackupsInPkg']
BACKUP_OUT = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForAllBackupsOutPkg']

BLOCKED_BLACK_LIST = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerBlackList']
BLOCKED_DUMP = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerDump']
BLOCKED_HASH = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilterHash']
BLOCKED_VIRUS = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilterVirus']
BLOCKED_CONTENT = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerContent']
BLOCKED_WHITE_LIST = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerWhiteList']
BLOCKED_ZIP = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerZip']
BLOCKED_DSP = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerDsp']
# Директории для временного хранения файлов
EXTERNAL_MEDO = config['DirectoriesSettings']['SettingTmpDirectories']['SettingDirectoriesForExternalProcessing']['PathToDirForExternalProcessingFromMedo']
EXTERNAL_SED = config['DirectoriesSettings']['SettingTmpDirectories']['SettingDirectoriesForExternalProcessing']['PathToDirForExternalProcessingFromServerSed']
EXTERNAL_DSP = config['DirectoriesSettings']['SettingTmpDirectories']['SettingDirectoriesForExternalProcessing']['PathToDirForExternalProcessingFromArmDsp']

CREATE_INFO_FILES = config['DirectoriesSettings']['SettingTmpDirectories']['PathToDirCreateInfoFiles']
CREATE_ACKNOWLEDGMENT = config['DirectoriesSettings']['SettingTmpDirectories']['PathToDirCreateAcknowledgment']
ZIP_UNPACK = config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirUnpackZipFiles']
TMP_MEDO = config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirHandlerPkgFromMedo']
TMP_SED = config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirHandlerPkgFromServerSed']
TMP_DSP = config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirHandlerPkgFromArmDsp']
STORAGE_PKG = config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirStoragePkgForServerSed']
STORAGE_INFO_FILES_IN = config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirStorageInfoFilesForServerSed']
STORAGE_INFO_FILES_OUT = config['DirectoriesSettings']['SettingTmpDirectories']['PathToTmpDirStorageInfoFilesFromServerSed']

# Настройки функционирования программы
SEND_INFO_FILES = config['FunctionalSettings']['GeneralSettings']['SendInfoFiles']
SEND_AUTO_RESPONSE = config['FunctionalSettings']['GeneralSettings']['SendAutoResponse']
USE_INTEGRITY_CONTROL = config['FunctionalSettings']['GeneralSettings']['HashSettings']['UseIntegrityControl']
TIME_STAMP = config['FunctionalSettings']['GeneralSettings']['PkgReceiptDelay']

USE_CONTENT_FILTER = config['FunctionalSettings']['FilterSettings']['UseContentFiler']
USE_NESTING_ZIP_FILTER = config['FunctionalSettings']['FilterSettings']['UseNestingZipFiler']
USE_WHITE_LIST_FILTER = config['FunctionalSettings']['FilterSettings']['UseWhiteListFiler']

WHITE_LIST_EXTENSION = config['FunctionalSettings']['WhiteListExtension']
DSP_MARKS = config['FunctionalSettings']['Marks']

# Типы пакетов МЭДО
CONTAINER = "Транспортный контейнер"
ACKNOWLEDGMENT = "Квитанция"
NOTIFICATIONS = "Уведомление"
DOCUMENT = "Документ"