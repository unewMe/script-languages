from helpers.entries_type import LogTuple
from typing import Any, Optional, TypedDict
from datetime import datetime

# We can also use TypedDict to define the type of the dictionary. Comment secion is for alternative
# class LogDict(TypedDict):
#     hostname: Optional[str]
#     datetime: Optional[datetime]
#     http_request: Optional[str]
#     status_code: int
#     byte_size: int

LogsDict = dict[str, list[dict[str, Any]]]


def entry_to_dict(log_tuple: LogTuple) -> dict[str, Any]:
    return log_tuple._asdict()
    # return {
    #     "hostname": log_tuple.hostname,
    #     "datetime": log_tuple.datetime,
    #     "http_request": log_tuple.http_request,
    #     "status_code": log_tuple.status_code,
    #     "byte_size": log_tuple.byte_size
    # }


def log_to_dict(logs: list[LogTuple]) -> LogsDict:
    res_dict = {}
    for log in logs:
        if host := log.hostname:
            res_dict.setdefault(host, []).append(entry_to_dict(log))

    return res_dict


def get_addrs(logs_dict: LogsDict) -> list[str]:
    return list(logs_dict.keys())


def print_dict_entry_dates(logs_dict: LogsDict, status_code: int = 200):
    for host, logs in logs_dict.items():

        lowest_date = min(logs, key=lambda log: log["datetime"])["datetime"]
        highest_date = max(logs, key=lambda log: log["datetime"])["datetime"]
        logs_len = len(logs)
        ratio = 1

        if logs_len != 0:
            ratio = len([log for log in logs if log["status_code"] == status_code]) / logs_len

        print(f"Host: {host}", f"Request: {len(logs)}", f"From date: {lowest_date}",
              f"To date: {highest_date}", f"Status 200 ratio: {ratio:.2}", sep=" ------ ", end="\n\n")
