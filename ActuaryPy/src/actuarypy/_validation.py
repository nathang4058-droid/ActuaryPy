import math
from numbers import Integral, Real

def real(value, name):
    if isinstance(value, bool) or not isinstance(value, Real) or not math.isfinite(value):
        raise ValueError(f"{name} must be a finite real number")
    return float(value)

def nonnegative(value, name):
    value = real(value, name)
    if value < 0:
        raise ValueError(f"{name} must be nonnegative")
    return value

def positive(value, name):
    value = real(value, name)
    if value <= 0:
        raise ValueError(f"{name} must be positive")
    return value

def integer(value, name, minimum=1):
    if isinstance(value, bool) or not isinstance(value, Integral) or value < minimum:
        raise ValueError(f"{name} must be an integer >= {minimum}")
    return int(value)

def probability(value, name="probability"):
    value = real(value, name)
    if not 0 < value < 1:
        raise ValueError(f"{name} must be strictly between 0 and 1")
    return value
