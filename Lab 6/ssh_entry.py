
from datetime import datetime
from enum import Enum
from ipaddress import IPv4Address

from helpers.time import TimeCounter
import re
import abc


class MessageType(Enum):
    CORRECT_PASSWORD = "Accepted password"
    INVALID_PASSWORD = "Failed password"
    ERROR = "error"
    OTHER = "other"


class SSHLogEntry(metaclass=abc.ABCMeta):
    """An abstract class representing an entry in an SSH log."""

    timestamp_str: str
    host: str | None
    pid: int
    message: str
    _original_line: str

    _time_counter = TimeCounter()

    log_pattern = r'(?P<timestamp>\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})\s+(?P<base_host>\S*)\s+sshd\[(?P<pid>\d+)\]:\s+(?P<msg>[^[]+)(?:\[[^\]]+\])?'
    user_pattern = r"(?:Accepted password for|Invalid user|invalid user|Failed password for(?: invalid user)?|session opened for user|session closed for user)\s+(\S+)"
    error_pattern = r'error:\s+(\S+)'
    port_pattern = r'port (\d+)'

    _ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'


    def __init__(self, timestamp_str: str, host: str | None, pid: str, message: str, original_line: str):
        self.timestamp_str = timestamp_str
        self.host = host
        self.pid = int(pid)
        self.message = message
        self._original_line = original_line.strip()

    @abc.abstractmethod
    def validate(self):
        """Method to validate the entry with log pattern."""

        match = re.match(self.log_pattern, self._original_line)
        return self.timestamp_str == match.group('timestamp') and (
                self.host == match.group('base_host')) and (
                self.pid == int(match.group('pid'))) and (
                self.message == match.group('msg'))


    def __str__(self):
        return self._original_line

    def __repr__(self):
        return f"{self.__class__.__name__} {self._original_line}"

    def __eq__(self, other):
        return self.timestamp == other.timestamp and self.host == other.host and self.pid == other.pid and self.message == other.message and self._original_line == other._original_line
    def __lt__(self, other):
        return self.timestamp < other.timestamp

    def __gt__(self, other):
        return self.timestamp > other.timestamp

    @property
    @abc.abstractmethod
    def type(self):
        pass

    @property
    def timestamp(self) -> datetime:
        return self._time_counter.parse_timestamp(self.timestamp_str)


    def __get_ipv4s_from_log(self) -> list[str]:
        """Method to extract all IPv4 addresses from the log message."""

        return re.findall(self._ip_pattern, self.message)

    @property
    def ipv4(self) -> IPv4Address | None:
        ipv4s = self.__get_ipv4s_from_log()
        return IPv4Address(ipv4s[0]) if ipv4s else None

    @property
    def has_ipv4(self) -> bool:
        return bool(self.__get_ipv4s_from_log())



class SSHLogEntryPassword(SSHLogEntry, metaclass=abc.ABCMeta):
    """An abstract class representing an entry in an SSH log that contains a password."""

    port: int | None
    user: str | None

    def __init__(self, timestamp_str: str, host: str | None, pid: str, message: str, user: str | None, port: int | None,
                 original_line: str):
        super().__init__(timestamp_str, host, pid, message, original_line)
        self.port = port
        self.user = user


    def validate(self):
        """Method to validate the entry."""

        return super().validate() and self.port == self._extract_port() and self.user == self._extract_user()


    def _extract_user(self) -> str | None:
        """Method to extract the user from the message."""

        match = re.search(self.user_pattern, self.message)
        return match.group(1) if match else None

    def _extract_port(self) -> int | None:
        """Method to extract the port from the message."""

        match = re.search(self.port_pattern, self.message)
        return int(match.group(1)) if match else None




class SSHLogEntryPasswordFailure(SSHLogEntryPassword):
    """A class representing an entry in an SSH log that contains a failed password."""

    _KEYWORD = MessageType.INVALID_PASSWORD.value

    @property
    def type(self) -> MessageType:
        return MessageType.INVALID_PASSWORD


class SSHLogEntryPasswordSuccess(SSHLogEntryPassword):
    """A class representing an entry in an SSH log that contains a successful password."""

    _KEYWORD = MessageType.CORRECT_PASSWORD.value

    @property
    def type(self) -> MessageType:
        return MessageType.CORRECT_PASSWORD


class SSHLogEntryError(SSHLogEntry):
    """A class representing an entry in an SSH log that contains an error."""

    error: str | None

    _KEYWORD = MessageType.ERROR.value

    def __init__(self, timestamp_str: str, host: str | None, pid: str, message: str, error: str | None, original_line: str):
        super().__init__(timestamp_str, host, pid, message, original_line)
        self.error = error

    def validate(self) -> bool:
        """Method to validate the entry."""

        return super().validate() and self.error == self._extract_error

    @property
    def _extract_error(self) -> str | None:
        """Method to extract the error from message."""

        match = re.search(self.error_pattern, self.message)
        return match.group(1) if match else None

    @property
    def type(self) -> MessageType:
        return MessageType.ERROR


class SSHLogEntryOther(SSHLogEntry):
    """A class representing an entry in an SSH log that does not fit any other type."""

    _KEYWORD = MessageType.OTHER.value

    def __init__(self, timestamp_str: str, host: str | None, pid: str, message: str, original_line: str):
        super().__init__(timestamp_str, host, pid, message, original_line)

    def validate(self) -> bool:
        """Method to validate the entry - always returns True."""
        return True # Non sense

    @property
    def type(self) -> MessageType:
        return MessageType.OTHER
