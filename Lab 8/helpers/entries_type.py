from typing import NamedTuple, Optional
from datetime import datetime

from .parse_log import (
    get_hostname,
    get_datetime,
    get_status_code,
    get_byte_size,
    get_http_endpoint,
    get_http_method,
)


class LogTuple(NamedTuple):
    hostname: Optional[str]
    datetime: Optional[datetime]
    http_path: Optional[str]
    status_code: int
    byte_size: int
    method: Optional[str]
    original_line: str


def log_to_LogTuple(log: str) -> LogTuple:
    return LogTuple(hostname=get_hostname(log), datetime=get_datetime(log), http_path=get_http_endpoint(log),
                    status_code=get_status_code(log), byte_size=get_byte_size(log), method=get_http_method(log), original_line=log)


