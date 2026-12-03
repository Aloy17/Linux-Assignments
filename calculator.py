"""Simple calculator module with input validation."""

def _validate_numbers(a: float, b: float) -> None:
    if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
        raise TypeError("Inputs must be numeric (non-boolean)")

def add(a: float, b: float) -> float:
    _validate_numbers(a, b)
    return a + b

def subtract(a: float, b: float) -> float:
    _validate_numbers(a, b)
    return a - b
