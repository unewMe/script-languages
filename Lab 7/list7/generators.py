from functools import cache
from typing import Callable, Any



def make_generator(func: Callable[[int], Any]):
    """Return a generator that generates elements of a sequence defined by function."""
    def generator():
        n = 1
        while True:
            yield func(n)
            n += 1

    return generator


def make_generator_mem(func: Callable[[int], Any]):
    """Return a generator that generates elements of a sequence defined by memoized function."""
    @cache
    def memorized_func(n: int):
        return func(n)

    return make_generator(memorized_func)

def make_generator_mem_2(func: Callable[[int], Any]):
    """BAD VERSION NOT RECOMMENDED! Return a generator that generates elements of a sequence defined by memoized function."""
    memo = {}
    original_func = func

    def memoized_func(n: int):
        if n in memo:
            return memo[n]
        result = original_func(n)
        memo[n] = result
        return result

    globals()[func.__name__] = memoized_func

    return make_generator(memoized_func)
