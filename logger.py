import logging
from logging.handlers import RotatingFileHandler

LOG_FILE = 'chat.log'

# Create logger
logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# Creating a Rotating File Handler
handler = RotatingFileHandler(LOG_FILE,maxBytes=1_000_000,backupCount=3)

# Create formatter and set it for handler
formatter = logging.Formatter('[%(asctime)s] %(message)s' , datefmt='%Y-%m-%d %H:%M:%S')
handler.setFormatter(formatter)

# add handler to logger
logger.addHandler(handler)

