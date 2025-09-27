from typing import Iterable, Callable, Any


def forall(pred: Callable[[Any], bool], iterable: Iterable[Any]) -> bool:
    """Return True if pred(x) is True for all x in iterable, False otherwise."""
    return all(pred(x) for x in iterable)


def exists(pred: Callable[[Any], bool], iterable: Iterable[Any]) -> bool:
    """Return True if pred(x) is True for some x in iterable, False otherwise."""
    return any(pred(x) for x in iterable)


def atleast(n: int, pred: Callable[[Any], bool], iterable: Iterable[Any]) -> bool:
    """Return True if pred(x) is True for at least n elements in iterable, False otherwise."""
    return sum(1 for x in iterable if pred(x)) >= n


def atmost(n: int, pred: Callable[[Any], bool], iterable: Iterable[Any]) -> bool:
    """Return True if pred(x) is True for at most n elements in iterable, False otherwise."""
    return sum(1 for x in iterable if pred(x)) <= n
