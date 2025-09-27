import logging
import sys
from helpers.ssh_entry import MessageType


def configure_logging(log_level):
    """"Method to configure logging for the whole logging system with two handlers: one for stdout and one for stderr and with log_level as a parameter."""

    # Setting log level for the whole logging system
    logging.basicConfig(encoding='utf-8', level=log_level)

    # Creating handler for level ERROR and above, which will be redirected to stderr
    error_handler = logging.StreamHandler(sys.stderr)
    error_handler.setLevel(logging.ERROR)
    error_format = logging.Formatter('STDERROR: %(levelname)s - %(message)s')
    error_handler.setFormatter(error_format)

    # Creating handler for level below ERROR, which will be redirected to stdout
    stdout_handler = logging.StreamHandler(sys.stdout)
    stdout_handler.setLevel(log_level)
    stdout_handler.addFilter(
        lambda record: record.levelno < logging.ERROR)  # Filter to redirect only logs below ERROR to stdout
    stdout_format = logging.Formatter('STDOUT: %(levelname)s - %(message)s')
    stdout_handler.setFormatter(stdout_format)

    # Adding handlers to the logger
    logger = logging.getLogger()
    logger.handlers = []
    logger.addHandler(error_handler)
    logger.addHandler(stdout_handler)


def send_msg(ssh_entry):
    """Method to send messages to the log system based on the message type of the ssh_entry."""

    # For each log entry, we log the number of bytes read
    logging.debug(f"{ssh_entry.timestamp}:\t {ssh_entry.bytes_size} bytes read")

    match ssh_entry.message_type:
        case MessageType.LOGIN_SUCCESS:
            logging.info(f"{ssh_entry.timestamp}:\t Successful login")
        case MessageType.DISCONNECT:
            logging.info(f"{ssh_entry.timestamp}:\t Disconnecting")
        case MessageType.LOGIN_FAILURE:
            logging.warning(f"{ssh_entry.timestamp}:\t Failed login")
        case MessageType.INVALID_USER:
            logging.error(f"{ssh_entry.timestamp}:\t Invalid user")
        case MessageType.INVALID_PASSWORD:
            logging.error(f"{ssh_entry.timestamp}:\t Invalid password")
        case MessageType.BREAK_IN_ATTEMPT:
            logging.critical(f"{ssh_entry.timestamp}:\t Break-in attempt")
