import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from calculator import add, subtract, multiply


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(10, 3) == 7
    assert subtract(0, 5) == -5
    assert subtract(4, 4) == 0


def test_subtract_operand_order():
    assert subtract(10, 3) == 7
    assert subtract(3, 10) == -7
    assert subtract(1, 0) == 1


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(-2, 5) == -10
    assert multiply(0, 99) == 0


def test_multiply_commutativity():
    assert multiply(3, 7) == multiply(7, 3)


def test_multiply_identity():
    assert multiply(42, 1) == 42
    assert multiply(1, 42) == 42
