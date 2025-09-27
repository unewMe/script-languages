from helpers.parse_log import get_datetime


def filter_by_day(log, day = 4):
    return current_date.weekday() == day if (current_date := get_datetime(log)) else False


if __name__ == "__main__":
    from helpers.iter_w_filter import filter_iter

    filter_iter(filter_by_day)
