from .iterables import logs


def filter_iter(filter_func):
    for line in logs():
        if filter_func(line):
            print(line, end="")
