import logging
import os
from core.config import get_log_path

class CustomLogger:
    def __init__(self, level=logging.INFO):
        self.logger = logging.getLogger(__name__)
        logging.basicConfig(
            filename=get_log_path(), #config.py
            level=level,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        #för att se logs i terminalen
        console_handler = logging.StreamHandler()
        console_handler.setLevel(level)
        self.logger.setLevel(level)
        self.logger.addHandler(console_handler)

    def info(self, msg):
        self.logger.info(msg)

    def warning(self, msg):
        self.logger.warning(msg)

    def error(self, msg):
        self.logger.error(msg)

    def debug(self, msg):
        self.logger.debug(msg)
        
    