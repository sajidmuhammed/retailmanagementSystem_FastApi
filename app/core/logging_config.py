import logging
from logging.handlers import RotatingFileHandler
import os
from fastapi import Request
from app.core import constants

LOG_DIR = constants.LOG_DIR
LOG_FILE = os.path.join(LOG_DIR, "app.log")

def setup_logging():
    os.makedirs(LOG_DIR, exist_ok=True)

    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(name)s - %(message)s"
    )

    # File handler (rotating)
    file_handler = RotatingFileHandler(
        LOG_FILE, maxBytes=5*1024*1024, backupCount=5
    )
    file_handler.setLevel(logging.INFO)
    file_handler.setFormatter(formatter)

    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(formatter)

    # Root logger
    logging.basicConfig(
        level=logging.INFO,
        handlers=[file_handler, console_handler],
    )


def log_request(request: Request, user_email: str | None = None, duration: float | None = None):
    """
    Logs incoming request info.
    """
    logger = logging.getLogger("requests")
    msg = f"{request.method} {request.url.path}"

    if user_email:
        msg += f" user={user_email}"

    if duration:
        msg += f" duration={duration:.3f}s"

    logger.info(msg)
