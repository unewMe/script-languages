from helpers.parse_log import get_hostname


def filter_by_domain(log, domain=".pl"):
    return hostname.endswith(domain) if (hostname := get_hostname(log)) else False


if __name__ == "__main__":
    from helpers.iter_w_filter import filter_iter

    filter_iter(filter_by_domain)
