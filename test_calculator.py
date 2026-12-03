import pytest
from calculator import add, subtract

def test_add():
    assert add(10, 5) == 15

def test_subtract():
    assert subtract(10, 5) == 5

def test_invalid_type():
    with pytest.raises(TypeError):
        add("10", 5)

def test_reject_boolean():
    with pytest.raises(TypeError):
        add(True, 1)
