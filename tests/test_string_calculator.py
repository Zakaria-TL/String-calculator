from src.string_calculator import add


def test_function_is_callable():
    add('')
def test_empty_returns_0():
    assert add('') == 0
