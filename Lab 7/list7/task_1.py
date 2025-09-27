def acronym(args: list[str]) -> str:
    """Returns an acronym of the given words."""
    return ''.join(word[0].upper() for word in args)


def median(args: list[float]) -> float:
    """Returns the median of the given numbers."""
    sorted_numbers = sorted(args)
    n = len(sorted_numbers)
    return sorted_numbers[n // 2] if n % 2 == 1 else (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2


def sqrt_n(n: float, precision: float = 1e-6) -> float:
    """Returns the square root of the given number with the given precision."""

    def sqrt_helper(guess: float) -> float:
        return guess if abs(guess ** 2 - n) < precision else sqrt_helper((guess + n / guess) / 2)

    return sqrt_helper(n)


def make_alpha_dict(phrase: str) -> dict[str, list[str]]:
    """Returns a dictionary where keys are letters from the given phrase and values are lists of words from the phrase that contain the key letter."""
    return {letter: [word for word in phrase.split() if letter in word] for letter in phrase if letter.isalpha()}


def flatten(lst: list[list]) -> list:
    """Flattens a list of lists."""
    return [item for sublist in lst for item in (flatten(sublist) if isinstance(sublist, (list, tuple)) else [sublist])]
