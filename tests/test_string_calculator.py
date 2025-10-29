import pytest

from src.string_calculator import add


@pytest.mark.parametrize('n , result',[
    ('' ,0),
    ('0', 0),
    ('1', 1),
    ('2', 2),
    ('3', 3),
])
def test_n_returns_correct_result(n, result):
    actual_result = add(n)
    assert actual_result == result

