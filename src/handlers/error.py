class ErrorHandlers:
    def __init__(self):
        pass
    
    def check_errors():
        if USE_CONTENT_FILTER is True and check_points.get_value('Content') is False:
            logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - Content Error')
            fs.mv(path_to_pkg, BLOCKED_CONTENT)
            backup_cp()
            if flag_sender == 'Medo':
                dsp_tag = check_points.get_value('Dsp')
                if dsp_tag is True:
                    fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
                else:
                    fs.mv(path_to_info_file, SED_INFO_FILES_IN)
            elif flag_sender == 'Sed':
                fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
            elif flag_sender == 'Dsp':
                fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
            return
                    
        if check_points.get_value('Zip') is False:
            logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - Zip Error')
            fs.mv(path_to_pkg, BLOCKED_ZIP)
            backup_cp()
            if flag_sender == 'Medo':
                dsp_tag = check_points.get_value('Dsp')
                if dsp_tag is True:
                    fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
                else:
                    fs.mv(path_to_info_file, SED_INFO_FILES_IN)
            elif flag_sender == 'Sed':
                fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
            elif flag_sender == 'Dsp':
                fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
            return
    
        if USE_WHITE_LIST_FILTER is True and check_points.get_value('WhiteList') is False:
            logger.print_error_log(f'Сообщение {pkg_name} заблокировано на сервере Шлюз. Причина - WhiteList Error')
            fs.mv(path_to_pkg, BLOCKED_WHITE_LIST)
            backup_cp()
            if flag_sender == 'Medo':
                dsp_tag = check_points.get_value('Dsp')
                if dsp_tag is True:
                    fs.mv(path_to_info_file, DSP_INFO_FILES_IN)
                else:
                    fs.mv(path_to_info_file, SED_INFO_FILES_IN)
            elif flag_sender == 'Sed':
                fs.mv(path_to_info_file, SED_INFO_FILES_OUT)
            elif flag_sender == 'Dsp':
                fs.mv(path_to_info_file, DSP_INFO_FILES_OUT)
            return