from list7.generators import *
from list7.my_math import fibonacci
import pytest


# test_make_generator with fibonacci sequence
@pytest.mark.parametrize("test_make_generator_fibonacci, n_elements, exp_result",
                         [(make_generator_mem(fibonacci), 5, [0, 1, 1, 2, 3]),
                          (make_generator_mem(fibonacci), 10, [0, 1, 1, 2, 3, 5, 8, 13, 21, 34])])
def test_make_generator_fibonacci(test_make_generator_fibonacci, n_elements, exp_result):
    def take_n_elements(generator, n):
        generator = generator()
        return [next(generator) for _ in range(n)]

    assert take_n_elements(test_make_generator_fibonacci, n_elements) == exp_result


# test make_generator with lambda which hide next element of arythmetic sequence

@pytest.mark.parametrize("test_make_generator_lambda, n_elements, exp_result",
                         [(make_generator_mem(lambda x: 1 + (x - 1)), 5, [1, 2, 3, 4, 5]),
                          (make_generator_mem(lambda x: 2 + (x - 1) * 2), 5, [2, 4, 6, 8, 10])])
def test_make_generator_lambda(test_make_generator_lambda, n_elements, exp_result):
    def take_n_elements(generator, n):
        generator = generator()
        return [next(generator) for _ in range(n)]

    assert take_n_elements(test_make_generator_lambda, n_elements) == exp_result

# test make_generator with lambda which hide next element of geometric sequence

@pytest.mark.parametrize("test_make_generator_lambda, n_elements, exp_result",
                            [(make_generator_mem(lambda x: 1 * 2 ** (x - 1)), 5, [1, 2, 4, 8, 16]),
                            (make_generator_mem(lambda x: 2 * 3 ** (x - 1)), 5, [2, 6, 18, 54, 162])])
def test_make_generator_lambda(test_make_generator_lambda, n_elements, exp_result):
    def take_n_elements(generator, n):
        generator = generator()
        return [next(generator) for _ in range(n)]

    assert take_n_elements(test_make_generator_lambda, n_elements) == exp_result