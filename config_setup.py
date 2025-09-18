import configparser
import logging

def setup_config_and_logging():
    config = configparser.ConfigParser()
    config.read('config.ini')

    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(levelname)s - %(message)s',
        handlers=[
            logging.FileHandler("automation.log"),
            logging.StreamHandler()
        ]
    )
    return config