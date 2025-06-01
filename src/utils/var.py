from modules.config import config

""" <------------Назначаем константы------------> """
""" <------------Для директорий------------> """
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
BACKUP_INFO_FILES = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForAllBackupsInfoFiles']

BLOCKED_BLACK_LIST = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerBlackList']
BLOCKED_DUMP = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerDump']
BLOCKED_HASH = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilterHash']
BLOCKED_VIRUS = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilterVirus']
BLOCKED_CONTENT = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerContent']
BLOCKED_WHITE_LIST = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerWhiteList']
BLOCKED_ZIP = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerZip']
BLOCKED_XML = config['DirectoriesSettings']['SettingDirectoriesForBackups']['PathToDirForBackupsFilerXML']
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

""" <------------Функциональные настройки------------> """
# Режим работы СПО
OPERATING_MODE = config['FunctionalSettings']['OperatingMode']

# Режим отправки пактов при наличии в системе выделенного арма для дсп
SENDING_MODE = config['FunctionalSettings']['SettingForSecondOperatingMod']['SendingMode']

# Создавать нулевые файлы в случае если пакеты с обезличенным ДСП содержимым отправляются на СЭД
CREATE_NULL_FILES = config['FunctionalSettings']['SettingForSecondOperatingMod']['SettingForFirstSendingMode']['CreateNullFiles']

# Настройки фильтров
USE_CONTENT_FILTER = config['FunctionalSettings']['FilterSettings']['UseContentFiler']
USE_NESTING_ZIP_FILTER = config['FunctionalSettings']['FilterSettings']['UseNestingZipFiler']
USE_WHITE_LIST_FILTER = config['FunctionalSettings']['FilterSettings']['UseWhiteListFiler']

# Задержка обработки пакета при получении
TIME_STAMP = config['FunctionalSettings']['GeneralSettings']['PkgReceiptDelay']

# Использования контроля целостности при копировании файлов
USE_INTEGRITY_CONTROL = config['FunctionalSettings']['GeneralSettings']['UseIntegrityControl']

# Параметры для работы с архивами
MAX_ZIP = config['FunctionalSettings']['GeneralSettings']['CountMaxZipFileInMsg']
MAX_ZIP_NESTING = config['FunctionalSettings']['GeneralSettings']['CountMaxZipFileNestingInMsg']

# Множитель потоков
THREAD_MULTIPLIER = config['FunctionalSettings']['GeneralSettings']['ThreadMultiplier']

# Использовать ли отправку информационных файлов
SEND_INFO_FILES = config['FunctionalSettings']['GeneralSettings']['SendInfoFiles']

# Настройка отправки уведомлений на электронную почту
SEND_EMAIL_RESPONSE = config['FunctionalSettings']['GeneralSettings']['SendEmailNotification']

RECIPIENTS_EMAIL = config['FunctionalSettings']['GeneralSettings']['EmailSettings']['EmailRecipientNotifications']
IP_SMTP_SERVER = config['FunctionalSettings']['GeneralSettings']['EmailSettings']['IpAddressSMTPServer']
PORT_SMTP_SERVER = config['FunctionalSettings']['GeneralSettings']['EmailSettings']['Port']
USE_TLS = config['FunctionalSettings']['GeneralSettings']['EmailSettings']['UseTLS']
USE_SSL = config['FunctionalSettings']['GeneralSettings']['EmailSettings']['UseSSL']
PATH_TO_CRED = config['FunctionalSettings']['GeneralSettings']['EmailSettings']['PathToCredentialsFile']
GATE_EMAIL_NAME = config['FunctionalSettings']['GeneralSettings']['EmailSettings']['EmailGate']

# Настройка отправки автоматических квитанций
SEND_AUTO_RESPONSE = config['FunctionalSettings']['GeneralSettings']['SendAutoResponse']
UID_ORG = config['FunctionalSettings']['GeneralSettings']['AutoResponseSettings']['UIDOrganization']
NAME_ORG = config['FunctionalSettings']['GeneralSettings']['AutoResponseSettings']['NameOrganization']

# Список расширений для файлов доступных к передаче
WHITE_LIST_EXTENSION = config['FunctionalSettings']['WhiteListExtension']

# Список ДСП меток
DSP_MARKS = config['FunctionalSettings']['Marks']

# Типы пакетов МЭДО
CONTAINER = "Транспортный контейнер"
ACKNOWLEDGMENT = "Квитанция"
NOTIFICATIONS = "Уведомление"
DOCUMENT = "Документ"