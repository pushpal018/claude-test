import pytest

from calculator import add, divide, multiply, subtract


def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(10, 4) == 6


def test_multiply():
    assert multiply(3, 4) == 12


@pytest.mark.parametrize(
    "a, b, expected",
    [(10, 2, 5), (7, 2, 3.5), (-9, 3, -3)],
)
def test_divide(a, b, expected):
    assert divide(a, b) == expected


def test_divide_float_precision():
    assert divide(1, 3) == pytest.approx(0.3333, rel=1e-3)


def test_divide_by_zero_raises():
    with pytest.raises(ZeroDivisionError, match="cannot divide by zero"):
        divide(1, 0)
