import argparse

parser = argparse.ArgumentParser()
parser.add_argument("-c",
                    "--config",
                    dest="path_to_config_file",
                    help="Путь до файла конфигурации")
argc = parser.parse_args()
#Путь до файла конфигурации ПО
config_path = argc.path_to_config_file
