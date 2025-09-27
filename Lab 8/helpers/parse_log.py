from datetime import datetime
from typing import Optional


def get_hostname(log: str) -> Optional[str]:
    try:
        return log.split(" ")[0]
    except IndexError:
        return None


def get_datetime(log: str, format="%d/%b/%Y:%H:%M:%S %z") -> Optional[datetime]:
    try:
        date_str = log.split("[")[1].split("]")[0]
        return datetime.strptime(date_str, format)
    except (IndexError, AttributeError, ValueError):
        return None


def get_split_and_cast(log: str, index: int, default=0) -> int:
    try:
        return int(log.split(" ")[index])
    except (ValueError, IndexError):
        return default


def get_status_code(log: str) -> int:
    return get_split_and_cast(log, -2)


def get_byte_size(log: str) -> int:
    return get_split_and_cast(log, -1)


def get_http_endpoint(log: str) -> Optional[str]:
    try:
        return log.split("\"")[-2].split(" ")[-2]
    except IndexError:
        return None


def get_file_extension(log: str) -> Optional[str]:
    try:
        return get_http_endpoint(log).split(".")[-1]
    except (IndexError, AttributeError):
        return None


def get_http_request(log: str) -> Optional[str]:
    try:
        splited_log = log.split("\"")[-2].split(" ")
        return splited_log[-3] + " " + splited_log[-2]
    except IndexError:
        return None


def get_http_method(log: str) -> Optional[str]:
    try:
        return log.split("\"")[-2].split(" ")[-3]
    except IndexError:
        return None
