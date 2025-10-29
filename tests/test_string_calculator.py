import pytest

from src.string_calculator import add


@pytest.mark.parametrize('n , result',[
    ('' ,0),
    ('0', 0),
    ('1', 1),
    ('2', 2),
    ('3', 3),
    ('4', 4),
    ('5', 5),
    ('6', 6),
    ('7', 7),
    ('8', 8),
    ('9', 9),
    ('10', 10),
    ('11', 11),
    ('0,0', 0),
    ('0,1', 1),
    ('1,0', 1),
    ('1,1', 2),
    ('2,0', 2),
    ('2,1', 3),
    ('30,50', 80),
])
def test_n_returns_correct_result(n, result):
    actual_result = add(n)
    assert actual_result == result
def test_calculator_raises_valueerror_if_more_than_two_numbers():
    with pytest.raises(ValueError):
        add("1,2,3")

