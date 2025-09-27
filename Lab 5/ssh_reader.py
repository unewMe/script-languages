from typing import Iterable

from ssh_parser import parse_ssh_entry
from helpers.ssh_entry import SSHEntry
from logging_info import send_msg


def ssh_reader(file_path: str) -> Iterable[SSHEntry]:
    """Generator function to read an SSH log file, send logging messages and yield SSHEntry objects."""
    with open(file_path) as f:
        for line in f:
            ssh_entry = parse_ssh_entry(line)
            if ssh_entry:
                send_msg(ssh_entry)
                yield ssh_entry
