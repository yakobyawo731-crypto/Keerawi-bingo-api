"""Central logging setup."""
import logging
import os
from logging.handlers import RotatingFileHandler
from config.settings import LOGS_DIR

def setup_logging(name: str = "keerawi"):
    logger = logging.getLogger(name)
    if logger.handlers:
        return logger
    logger.setLevel(logging.INFO)
    fmt = logging.Formatter("%(asctime)s | %(levelname)s | %(name)s | %(message)s")
    # Console
    ch = logging.StreamHandler()
    ch.setFormatter(fmt)
    logger.addHandler(ch)
    # Files
    for fname, level in [
        ("app.log", logging.INFO),
        ("security.log", logging.WARNING),
        ("payments.log", logging.INFO),
        ("games.log", logging.INFO),
        ("audit.log", logging.INFO),
    ]:
        fh = RotatingFileHandler(
            os.path.join(LOGS_DIR, fname), maxBytes=2_000_000, backupCount=3, encoding="utf-8"
        )
        fh.setLevel(level)
        fh.setFormatter(fmt)
        logger.addHandler(fh)
    return logger
