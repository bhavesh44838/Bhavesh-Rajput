
import pytest

from app import (
    addition,
    subtraction,
    multiplication,
    division,
    power,
    square_root
)


def test_addition():
    assert addition(10, 20) == 30


def test_subtraction():
    assert subtraction(20, 10) == 10


def test_multiplication():
    assert multiplication(5, 4) == 20


def test_division():
    assert division(20, 5) == 4


def test_power():
    assert power(2, 3) == 8


def test_square_root():
    assert square_root(25) == 5


def test_division_by_zero():
    with pytest.raises(ZeroDivisionError):
        division(10, 0)


def test_negative_square_root():
    with pytest.raises(ValueError):
        square_root(-25)
