

def fibonacci(n: int) -> int:
    """Return n-th element of Fibonacci sequence."""
    def fibonacci_helper(n: int) -> int:
        if n == 0:
            return 0
        elif n == 1:
            return 1
        else:
            return fibonacci(n) + fibonacci(n - 1)
    return fibonacci_helper(n-1)

