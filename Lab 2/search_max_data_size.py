from helpers.parse_log import get_byte_size, get_http_endpoint
from helpers.iterables import logs


def search_max_data_size():
    max_path, max_bytes = max(((log, get_byte_size(log)) for log in logs()), key=lambda x: x[1])
    return max_bytes, get_http_endpoint(max_path)


if __name__ == "__main__":
    print(search_max_data_size())
