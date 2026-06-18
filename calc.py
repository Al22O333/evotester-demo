"""Demo module: a few small functions with normal and error paths."""


def add(a, b):
    return a + b


def safe_divide(a, b):
    if b == 0:
        raise ValueError("divisor must not be zero")
    return a / b


def parse_score(text):
    value = int(text)
    if value < 0 or value > 100:
        raise ValueError("score must be between 0 and 100")
    return value