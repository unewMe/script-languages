import argparse
import os
import sys
import time
from typing import Iterable


def follow_file(file) -> Iterable[str]:
    file.seek(0, os.SEEK_END)
    while True:
        current_position = file.tell()
        line = file.readline()
        if not line:
            time.sleep(1)
            current_size = os.stat(file.name).st_size
            if current_position > current_size:
                file.seek(0)
        else:
            yield line.strip()


def tail(filename: str | None, lines: int = 10, follow: bool = False) -> Iterable[str]:
    try:
        if filename:
            with open(filename, 'r',encoding='utf-8') as file:
                yield from map(lambda x: x.strip(), file.readlines()[-lines:])
                if follow:
                    yield from follow_file(file)
        # No file as argument so read from stdin
        elif sys.stdin.isatty():
            raise ValueError("No input file provided")
        else:
            yield from map(lambda x: x.strip(), sys.stdin.readlines()[-lines:])

    except FileNotFoundError:
        print(f"File not found: {filename}")
    except PermissionError:
        print(f"Permission denied: {filename}")


def get_args():
    parser = argparse.ArgumentParser()
    parser.add_argument("filename", nargs='?', help="Name of the file")
    parser.add_argument("-l", "--lines", type=int, default=10, help="Number of lines")
    parser.add_argument("-f", "--follow", action="store_true", help="Output appended data as the file grows")
    args = parser.parse_args()

    if args.lines is not None and args.lines <= 0:
        parser.error("Number of lines must be positive")
    return vars(args)

if __name__ == '__main__':
    arguments = get_args()
    for line in tail(**arguments):
        print(line)