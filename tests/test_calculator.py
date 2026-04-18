import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from calculator import add, subtract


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
