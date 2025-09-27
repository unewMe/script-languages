from datetime import time
from helpers.parse_log import get_datetime


def filter_by_time(log, f_time = time(hour = 22), t_time = time(hour = 6)):
    return f_time <= current_time.time() or current_time.time() <= t_time if (current_time := get_datetime(log)) else False


if __name__ == "__main__":
    from helpers.iter_w_filter import filter_iter

    filter_iter(filter_by_time)
