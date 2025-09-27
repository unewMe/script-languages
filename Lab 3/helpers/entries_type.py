from typing import NamedTuple, Optional
from datetime import datetime

from .parse_log import (
    get_hostname,
    get_datetime,
    get_status_code,
    get_byte_size,
    get_http_request,
)


class LogTuple(NamedTuple):
    hostname: Optional[str]
    datetime: Optional[datetime]
    http_request: Optional[str]
    status_code: int
    byte_size: int


def log_to_log_tuple(log: str) -> LogTuple:
    return LogTuple(hostname=get_hostname(log), datetime=get_datetime(log), http_request=get_http_request(log),
                    status_code=get_status_code(log), byte_size=get_byte_size(log))
