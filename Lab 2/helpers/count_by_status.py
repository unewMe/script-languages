from .parse_log import get_status_code
from .iterables import logs


def count_by_status(status):
    return sum(map(lambda log: get_status_code(log) == status, logs()))
