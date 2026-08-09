import pytest
from app.calculator import add, subtract, multiply, divide

@pytest.mark.smoke
def test_add():
    assert add(10, 20) == 30


def test_subtract():
    assert subtract(20, 10) == 10


def test_multiply():
    assert multiply(10, 20) == 200

@pytest.mark.regression
def test_divide():
    assert divide(20, 10) == 2

@pytest.mark.regression
def test_divide_by_zero():
    with pytest.raises(ValueError, match="Division by zero is not allowed"):
        divide(10, 0)