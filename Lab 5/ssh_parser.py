import re
from helpers.ssh_entry import SSHEntry


def parse_ssh_entry(ssh_entry: str) -> SSHEntry | None:
    """Parses a single SSH log entry and returns an SSHEntry object."""

    log_pattern = r'(\w{3}\s+\d{1,2}\s+\d{2}:\d{2}:\d{2})\s+(\S+)\s+sshd\[(\d+)\]:\s+([^[]+)(?:\[[^\]]+\])?'

    match = re.match(log_pattern, ssh_entry.strip())

    if match:
        return SSHEntry(*match.groups(), ssh_entry)
    else:
        return None
