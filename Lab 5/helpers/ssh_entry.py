from dataclasses import dataclass
from datetime import datetime
from enum import Enum, auto
from functools import cached_property

from .time import TimeCounter
import re


class MessageType(Enum):
    LOGIN_SUCCESS = "Accepted password",
    BREAK_IN_ATTEMPT = "POSSIBLE BREAK-IN ATTEMPT", "Too many authentication", "ignoring max retries",
    LOGIN_FAILURE = "authentication failure",
    INVALID_USER = "invalid user", "user unknown",
    INVALID_PASSWORD = "Failed password",
    DISCONNECT = "Connection closed", "Received disconnect", "Connection reset",
    OTHER = auto()

@dataclass(frozen=True)
class SSHEntry:
    timestamp_str: str
    host: str
    pid: int
    message: str
    original_line: str

    _time_counter = TimeCounter()
    _user_pattern = r"(?:Accepted password for|Invalid user|invalid user|Failed password for(?: invalid user)?|session opened for user|session closed for user)\s+(\S+)"
    _ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'


    def __str__(self):
        return self.original_line.strip()

    @cached_property
    def timestamp(self) -> datetime:
        return self._time_counter.parse_timestamp(self.timestamp_str)

    @cached_property
    def bytes_size(self) -> int:
        return len(self.original_line.encode('utf-8'))

    @cached_property
    def message_type(self) -> MessageType:
        ssh_message_lower = self.message.lower()
        for type in MessageType:
            if type is not MessageType.OTHER:
                terms = type.value
                for term in terms:
                    if re.search(term.lower(), ssh_message_lower):
                        return type

        return MessageType.OTHER

    @cached_property
    def user(self) -> str | None:
        match = re.search(self._user_pattern, self.message)

        return match.group(1) if match else None

    @cached_property
    def get_ipv4s_from_log(self) -> list[str]:
        return re.findall(self._ip_pattern, self.message)
