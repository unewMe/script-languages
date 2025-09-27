from list7.task_1 import *
import pytest


@pytest.mark.parametrize("test_acronym, exp_result",
                         [(['Least', 'Squares', 'Solution'], 'LSS'), (['Generalised', 'Linear', 'Model'], 'GLM'),
                          (['Who', 'Are', 'You'], 'WAY')])
def test_acronym(test_acronym, exp_result):
    assert acronym(test_acronym) == exp_result

@pytest.mark.parametrize("test_median, exp_result",
                         [([1, 2, 3, 4, 5], 3), ([1, 2, 3, 4, 5, 6], 3.5), ([1, 2, 3, 4, 5, 6, 7], 4)])
def test_median(test_median, exp_result):
    assert median(test_median) == exp_result


@pytest.mark.parametrize("test_sqrt_n, exp_result", [(4, 2), (9, 3), (16, 4)])
def test_sqrt_n(test_sqrt_n, exp_result):
    assert int(sqrt_n(test_sqrt_n)) == exp_result


@pytest.mark.parametrize("test_make_alpha_dict, exp_result", [("Who are you I am me I am you",
                                                               {'W': ['Who'], 'h': ['Who'], 'o': ['Who', 'you', 'you'],
                                                                'a': ['are', 'am', 'am'], 'r': ['are'],
                                                                'e': ['are', 'me'], 'y': ['you', 'you'],
                                                                'u': ['you', 'you'], 'I': ['I', 'I'],
                                                                'm': ['am', 'me', 'am']})])
def test_make_alpha_dict(test_make_alpha_dict, exp_result):
    assert make_alpha_dict(test_make_alpha_dict) == exp_result


@pytest.mark.parametrize("test_flatten, exp_result", [([[1, 2, 3], [4, 5, 6], [7, 8, 9]], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
                                                      ([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]],
                                                       [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12])])
def test_flatten(test_flatten, exp_result):
    assert flatten(test_flatten) == exp_result
