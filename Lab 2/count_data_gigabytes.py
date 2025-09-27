from helpers.parse_log import get_byte_size
from helpers.iterables import logs

_ONE_GIBIBYTE_IN_BYTES = 1024 ** 3

def count_data_gigabytes():
    return sum(map(get_byte_size, logs())) / _ONE_GIBIBYTE_IN_BYTES


if __name__ == "__main__":
    print(count_data_gigabytes())
