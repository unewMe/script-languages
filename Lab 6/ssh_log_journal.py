from ssh_entry import SSHLogEntry, MessageType, SSHLogEntryPasswordFailure, SSHLogEntryPasswordSuccess, \
    SSHLogEntryError, SSHLogEntryOther
from helpers.ssh_parser import parse_ssh_entry, user_from_ssh_entry, port_from_ssh_entry, error_from_ssh_entry
from ipaddress import IPv4Address
from datetime import datetime


class SSHLogJournal:
    """A journal of SSH log entries."""

    _ssh_entries: list[SSHLogEntry]

    def __init__(self):
        self._ssh_entries = []

    def __len__(self):
        return len(self._ssh_entries)

    def __iter__(self):
        return iter(self._ssh_entries)

    def __contains__(self, item):
        return item in self._ssh_entries

    def append(self, ssh_entry: str) -> None:
        """Append a new SSH log entry to the journal. The entry is parsed and added as an one of the SSHEntry subclasses."""

        entry = parse_ssh_entry(ssh_entry)
        if entry:
            if MessageType.CORRECT_PASSWORD.value in ssh_entry:
                ssh_obj = SSHLogEntryPasswordSuccess(*entry, user_from_ssh_entry(ssh_entry),
                                                     port_from_ssh_entry(ssh_entry), ssh_entry)

            elif MessageType.INVALID_PASSWORD.value in ssh_entry:
                ssh_obj = SSHLogEntryPasswordFailure(*entry, user_from_ssh_entry(ssh_entry),
                                                     port_from_ssh_entry(ssh_entry), ssh_entry)

            elif MessageType.ERROR.value in ssh_entry:
                ssh_obj = SSHLogEntryError(*entry, error_from_ssh_entry(ssh_entry), ssh_entry)

            else:
                ssh_obj = SSHLogEntryOther(*entry, ssh_entry)

            if ssh_obj.validate():
                self._ssh_entries.append(ssh_obj)

    def get_entries_by_ipv4(self, ipv4: IPv4Address) -> list[SSHLogEntry]:
        """Return all entries matching a single IPv4Address."""

        return [entry for entry in self._ssh_entries if entry.ipv4 == ipv4]

    def get_entries_by_timestamp(self, timestamp: datetime) -> list[SSHLogEntry]:
        """Return all entries matching a single datetime."""

        return [entry for entry in self._ssh_entries if entry.timestamp == timestamp]

    def get_entries_by_type(self, type: MessageType) -> list[SSHLogEntry]:
        """Return all entries matching a single MessageType."""

        return [entry for entry in self._ssh_entries if entry.type == type]



    def __getitem__(self, key: int | slice | IPv4Address | datetime) -> list[SSHLogEntry] | SSHLogEntry:
        """Return a single entry, a slice of entries, or first entry matching a single IPv4Address or datetime."""

        if isinstance(key, int):
            # Return a single entry for an integer key.
            return self._ssh_entries[key]

        elif isinstance(key, slice):
            # Return a slice of entries, considering IP or datetime ranges.
            start, stop, step = key.start, key.stop, key.step

            if isinstance(start, IPv4Address) or isinstance(stop, IPv4Address):
                return [entry for entry in self._ssh_entries if
                        (start is None or (entry.has_ipv4 and entry.ipv4 >= start))
                        and (stop is None or (entry.has_ipv4 and entry.ipv4 <= stop))][::step]

            elif isinstance(start, datetime) or isinstance(stop, datetime):
                return [entry for entry in self._ssh_entries if (start is None or entry.timestamp >= start)
                        and (stop is None or entry.timestamp <= stop)][::step]

            elif isinstance(start, int) or isinstance(stop, int) or (start is None and stop is None):
                # If the slice doesn't have IP or datetime, it's a range of indices.
                return self._ssh_entries[key]

            else:
                raise TypeError("Invalid slice key")


        elif isinstance(key, IPv4Address):
            # Return first entry matching a single IPv4Address.

            sub_entries = [entry for entry in self._ssh_entries if entry.ipv4 == key]

            if len(sub_entries) == 0:
                raise KeyError("No entries found for the given key")

            return sub_entries[0]

        elif isinstance(key, datetime):
            # Return first entry matching a single datetime.

            sub_entries = [entry for entry in self._ssh_entries if entry.timestamp == key]

            if len(sub_entries) == 0:
                raise KeyError("No entries found for the given key")

            return sub_entries[0]

        else:
            raise TypeError("Invalid key type")
