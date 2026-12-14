import pytest
from calculator import add, subtract, multiply, divide


def test_add():
    assert add(1, 2) == 3


def test_add_negative():
    assert add(-1, -2) == -3
    assert add(-5, 3) == -2


def test_subtract():
    assert subtract(5, 3) == 2


def test_subtract_negative():
    assert subtract(3, 5) == -2
    assert subtract(-3, -5) == 2
    assert subtract(-3, 5) == -8


def test_multiply():
    assert multiply(3, 4) == 12


def test_multiply_negative():
    assert multiply(-3, 4) == -12
    assert multiply(-3, -4) == 12


def test_divide():
    assert divide(8, 2) == 4


def test_divide_negative():
    assert divide(-8, 2) == -4
    assert divide(-8, -2) == 4


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(1, 0)
