import sys
from typing import Iterable


def _stdin() -> Iterable[str]:
    for line in sys.stdin:
        yield line


def logs() -> Iterable[str]:
    return _stdin()
