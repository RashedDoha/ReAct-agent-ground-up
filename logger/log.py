import logging

from utils.color_formatter import ColorFormatter


class Logger:
    """A singleton Logger class that provides methods for logging messages at different levels (info, warning, error, critical).
    The logger is configured to use a custom ColorFormatter for colored output in the console.
    """

    def __new__(cls):
        if not hasattr(cls, "instance"):
            cls.instance = super(Logger, cls).__new__(cls)
        return cls.instance

    def __init__(self):
        if getattr(self, "_initialized", False):
            return

        self.logger = logging.getLogger(__name__)
        if not self.logger.handlers:
            handler = logging.StreamHandler()
            handler.setFormatter(
                ColorFormatter("%(asctime)s - %(levelname)s - %(message)s")
            )
            self.logger.addHandler(handler)
        self.logger.setLevel(logging.INFO)
        self.logger.propagate = False
        self._initialized = True

    def log_info(self, message: str):
        self.logger.info(message)

    def log_warning(self, message: str):
        self.logger.warning(message)

    def log_error(self, message: str):
        self.logger.error(message)

    def log_critical(self, message: str):
        self.logger.critical(message)
