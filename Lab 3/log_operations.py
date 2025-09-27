import sys

from helpers.entries_type import LogTuple, log_to_log_tuple


def read_log() -> list[LogTuple]:
    for log in sys.stdin:
        yield log_to_log_tuple(log)


def sort_log(logs: list[LogTuple], sort_key: int = 0) -> list[LogTuple]:
    try:
        return sorted(logs, key=lambda log: log[sort_key])
    except IndexError:
        return logs


def print_entries(logs: list[LogTuple]):
    for log in logs:
        print(log)
