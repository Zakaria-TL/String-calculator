from src.string_calculator import add



def test_empty_returns_0():
    assert add('') == 0
def test_0_returns_0():
    assert add('0') == 0

