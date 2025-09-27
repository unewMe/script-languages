from helpers.entries_type import LogTuple
from itertools import tee

def get_entries_by_addr(logs: list[LogTuple], adress: str) -> list[LogTuple]:
    return list(filter(lambda log: log.hostname == adress if log.hostname else False, logs))


def get_entries_by_code(logs: list[LogTuple], status: int) -> list[LogTuple]:
    return list(filter(lambda log: log.status_code == status, logs))


def get_entries_by_extension(logs: list[LogTuple], extension: str) -> list[LogTuple]:
    return list(filter(lambda log: log.http_request.endswith(extension) if log.http_request else False, logs))


def get_failed_reads(logs: list[LogTuple], return_joined: bool = True) -> list[LogTuple] | tuple[list[LogTuple], list[LogTuple]]:
    iter1,iter2 = tee(logs)
    list_4xx = list(filter(lambda log: 400 <= log.status_code < 500, iter1))
    list_5xx = list(filter(lambda log: 500 <= log.status_code < 600, iter2))

    if not return_joined:
        return list_4xx, list_5xx

    return list_4xx + list_5xx


# Alternative version for presentation
# def get_failed_enteries(logs: list[LogTuple], return_joined: bool = True) -> list[LogTuple] | tuple[list[LogTuple], list[LogTuple]]:
#     list_4xx = []
#     list_5xx = []
#
#     for log in logs:
#         if 400 <= log.status_code < 500:
#             list_4xx.append(log)
#         elif 500 <= log.status_code < 600:
#             list_5xx.append(log)
#
#     if not return_joined:
#         return list_4xx, list_5xx
#
#     return list_4xx + list_5xx
