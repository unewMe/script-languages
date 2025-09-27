import pytest
from list7.PasswordGenerator import PasswordGenerator

@pytest.mark.parametrize("test_password, exp_result", [(PasswordGenerator(length=5, charset="abc", count=1), 5), (PasswordGenerator(length=10, charset="abc", count=1), 10), (PasswordGenerator(length=5, charset="abc", count=5), 5), (PasswordGenerator(length=10, charset="abc", count=5), 10)])
def test_password_with_for(test_password, exp_result):
    for i in test_password:
        assert len(i) == exp_result

@pytest.mark.parametrize("test_password, exp_result", [(PasswordGenerator(length=5, charset="abc", count=1), 5), (PasswordGenerator(length=10, charset="abc", count=1), 10), (PasswordGenerator(length=5, charset="abc", count=5), 5), (PasswordGenerator(length=10, charset="abc", count=5), 10)])
def test_password_with_next(test_password, exp_result):
    while True:
        try:
            assert len(next(test_password)) == exp_result
        except StopIteration:
            break

@pytest.mark.parametrize("test_password, exp_result", [(PasswordGenerator(length=5, charset="abc", count=1), 5), (PasswordGenerator(length=10, charset="abc", count=1), 10), (PasswordGenerator(length=5, charset="abc", count=5), 5), (PasswordGenerator(length=10, charset="abc", count=5), 10)])
def test_password_contains_only_charset(test_password, exp_result):
    for i in test_password:
        assert all(c in test_password.charset for c in i)
