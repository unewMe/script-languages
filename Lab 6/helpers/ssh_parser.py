import re
from list6.ssh_entry import SSHLogEntry


def parse_ssh_entry(ssh_entry: str) -> tuple[str] | None:
    """Parses an SSH entry and returns a tuple of the parsed values. If the entry is invalid, returns None."""

    match = re.match(SSHLogEntry.log_pattern, ssh_entry.strip())
    return match.groups() if match else None


def port_from_ssh_entry(ssh_entry: str) -> int | None:
    """Extracts the port from an SSH entry. If the entry is invalid, returns None."""

    match = re.search(SSHLogEntry.port_pattern, ssh_entry.strip())
    return int(match.group(1)) if match else None


def user_from_ssh_entry(ssh_entry: str) -> str | None:
    """Extracts the user from an SSH entry. If the entry is invalid, returns None."""

    match = re.search(SSHLogEntry.user_pattern, ssh_entry.strip())
    return match.group(1) if match else None


def error_from_ssh_entry(ssh_entry: str) -> str | None:
    """Extracts the error from an SSH entry. If the entry is invalid, returns None."""

    match = re.search(SSHLogEntry.error_pattern, ssh_entry.strip())
    return match.group(1) if match else None
