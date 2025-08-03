# logger.py
import logging

# Log file path (can be absolute or relative)
LOG_FILE = 'chat.log'

# Set up logging config
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format='[%(asctime)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

# You can expose a shortcut logger object if preferred
logger = logging.getLogger(__name__)

from logging.handlers import RotatingFileHandler

handler = RotatingFileHandler('chat.log', maxBytes=1000000, backupCount=3)
formatter = logging.Formatter('[%(asctime)s] %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
handler.setFormatter(formatter)

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)
logger.addHandler(handler)
