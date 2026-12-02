import math


def derivative(f, x):
    h = 0.0001
    return (f(x + h) - f(x - h)) / (2 * h)


def square(x):
    return x**2


print(derivative(square, 3))
print(derivative(math.sin, 0))
