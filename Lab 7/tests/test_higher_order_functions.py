import pytest
from list7.higher_order_functions import forall, exists, atleast, atmost


@pytest.mark.parametrize("predicate, data, exp_result",
                         [(lambda x: x > 0, [1, 2, 3], True), (lambda x: x > 0, [1, -2, -3], False), (lambda x: x > 0, [2,2,1,1], True)])
def test_forall(predicate, data, exp_result):
    assert forall(predicate, data) == exp_result


@pytest.mark.parametrize("predicate, data, exp_result",
                         [(lambda x: x > 0, [1, 2, 3], True), (lambda x: x > 0, [-1, -2, -3], False)])
def test_exists(predicate, data, exp_result):
    assert exists(predicate, data) == exp_result


@pytest.mark.parametrize("predicate, data, n, exp_result",
                         [(lambda x: x > 0, [1, 2, 3], 2, True), (lambda x: x > 0, [-1, -2, -3], 2, False)])
def test_atleast(predicate, data, n, exp_result):
    assert atleast(n, predicate, data) == exp_result


@pytest.mark.parametrize("predicate, data, n, exp_result",
                         [(lambda x: x > 0, [1, 2, 3], 2, False), (lambda x: x > 0, [-1, -2, -3], 2, True)])
def test_atmost(predicate, data, n, exp_result):
    assert atmost(n, predicate, data) == exp_result
