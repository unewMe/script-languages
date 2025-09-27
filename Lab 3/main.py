from log_operations import *
from pprint import pprint
from filtering import *
from dicts_operations import log_to_dict, get_addrs, print_dict_entry_dates

if __name__ == "__main__":
    # 2 task

    # a
    logs = read_log()
    # print_entries(logs)
    # b
    # print_entries(sort_log(logs, 4))
    # c
    # print_entries(get_entries_by_addr(logs, "157.142.216.104"))
    # d
    # print_entries(get_entries_by_code(logs, 200))
    # e
    # print_entries(get_failed_reads(logs, False)[0])
    # f
    # print_entries(get_entries_by_extension(logs, "jpg"))

    # g is used to print tuples

    # 3 task
    # a is used to enter the dict
    # b
    logs_dict = log_to_dict(logs)
    # pprint(logs_dict)
    # c
    # pprint(get_addrs(logs_dict))
    # d
    print_dict_entry_dates(logs_dict)
