from helpers.parse_log import get_file_extension
from helpers.iterables import logs


def count_graphic_ratio(file_extension = ("jpg", "jpeg", "xmb", "gif")):

    graphic_files = 0
    rest_files = 0

    for log in logs():
        if get_file_extension(log) in file_extension:
            graphic_files += 1
        else:
            rest_files += 1

    if rest_files == 0 and graphic_files == 0:
        return 0
    elif rest_files == 0:
        return float("inf")
    else:
        return graphic_files / rest_files


if __name__ == "__main__":
    print(count_graphic_ratio())
