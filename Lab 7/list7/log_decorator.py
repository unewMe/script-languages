import inspect
import logging
import time
from functools import wraps
from typing import Callable, Any


def log(level: str = 'DEBUG'):
    """Decorator that logs function calls and class instances with specified logging level."""
    logging.basicConfig(level=getattr(logging, level))

    def decorator(obj: Callable):
        if inspect.isclass(obj):
            # Class decorator
            class WrappedClass(obj):
                @wraps(obj)
                def __init__(self, *args, **kwargs):
                    super().__init__(*args, **kwargs)
                    logging.log(getattr(logging, level),
                                f"Instance of {obj.__name__} created with args {args}, kwargs {kwargs}.")

            return WrappedClass
        else:
            # Function decorator
            @wraps(obj)
            def wrapper(*args, **kwargs):
                start_time = time.time()
                result = obj(*args, **kwargs)
                end_time = time.time()
                duration = end_time - start_time
                logging.log(getattr(logging, level),
                            f"Function {obj.__name__} called with args {args}, kwargs {kwargs}. "
                            f"Returned {result}. Duration {duration:.4f} seconds.")
                return result

            return wrapper

    return decorator


@log('INFO')
def example_function(x: Any, y: Any):
    time.sleep(2)
    return x + y


@log('INFO')
class ExampleClass:
    def __init__(self, name: str):
        self.name = name


if __name__ == "__main__":
    result = example_function(5, 3)
    instance = ExampleClass("Tester")
