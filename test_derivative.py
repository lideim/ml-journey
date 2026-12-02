import math
from derivative import derivative, square


def test_square():
    assert round(derivative(square, 3), 3) == 6


def test_sin():
    assert round(derivative(math.sin, 0), 3) == round(math.cos(0), 3)
