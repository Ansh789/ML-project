import logging
import logging
import os
from datetime import datetime
from typing import Optional


# Directory for log files (created on import)
LOGS_DIR = os.path.join(os.getcwd(), "logs")
os.makedirs(LOGS_DIR, exist_ok=True)


def _log_file_path() -> str:
    return os.path.join(LOGS_DIR, f"{datetime.now().strftime('%m_%d_%Y_%H_%M_%S')}.log")


def get_logger(name: Optional[str] = None) -> logging.Logger:
    """Return a configured logger.

    - Safe to call multiple times; won't add duplicate handlers.
    - Creates a new timestamped file per process run.
    """
    name = name or __name__
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)

    formatter = logging.Formatter(
        "[%(asctime)s] [%(levelname)s] [%(filename)s:%(lineno)d] - %(message)s"
    )

    # File handler
    fh = logging.FileHandler(_log_file_path())
    fh.setLevel(logging.INFO)
    fh.setFormatter(formatter)
    logger.addHandler(fh)

    # Stream handler (console)
    sh = logging.StreamHandler()
    sh.setLevel(logging.INFO)
    sh.setFormatter(formatter)
    logger.addHandler(sh)

    return logger


if __name__ == "__main__":
    logger = get_logger("__main__")
    logger.info("Logging has started")