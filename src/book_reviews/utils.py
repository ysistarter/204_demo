"""Arithmetic helpers used to demonstrate pytest features."""


def add(a, b):
    if isinstance(a, str) or isinstance(b, str):
        raise ValueError("args must be numeric")
    return a + b


def calculate_total(calculator, a, b):
    """Delegate to a collaborator object. Used for the MagicMock demo."""
    return calculator.add(a, b)
