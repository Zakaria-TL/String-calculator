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
    ('20,40', 60),
    ('20,150', 170),
    ('400,400', 800),
    ('2000,745', 2745),
    ('10000,10000', 20000),
    ('50000,9000', 59000),
    ('7777,5555', 13332),
    ('5485,2102', 7586),
    ('48851,64885', 113736),
    ('23558,84545', 108103),
])
def test_n_returns_correct_result(n, result):
    actual_result = add(n)
    assert actual_result == result
def test_calculator_raises_valueerror_if_more_than_two_numbers():
    with pytest.raises(ValueError):
        add("1,2,3")

