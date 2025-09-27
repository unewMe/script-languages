from helpers.parse_log import get_status_code


def filter_by_code(log, code = 200):
    return get_status_code(log) == code


if __name__ == "__main__":
    from helpers.iter_w_filter import filter_iter

    filter_iter(filter_by_code)
