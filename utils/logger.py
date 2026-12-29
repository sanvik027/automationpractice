import logging


def get_logger():

    logger = logging.getLogger(
        "automation_framework"
    )

    logger.setLevel(logging.INFO)

    if not logger.handlers:

        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )

        # Console Logs
        console_handler = logging.StreamHandler()
        console_handler.setFormatter(
            formatter
        )

        # File Logs
        file_handler = logging.FileHandler(
            "logs/automation.log"
        )

        file_handler.setFormatter(
            formatter
        )

        logger.addHandler(
            console_handler
        )

        logger.addHandler(
            file_handler
        )

    return logger