import pytest
import calculator

@pytest.mark.parametrize("a,b,expected", [
    (2,3,5),
    (10,5,15),
    (-2,2,0),
])
def test_add(a,b,expected):
    assert calculator.add(a,b) == expected

def test_subtract():
    assert calculator.subtract(5,3) == 2

def test_multiply(): 
    assert calculator.multiply(5,3) == 15

def test_divide(): 
    assert calculator.divide(6,3) == 2

def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculator.divide(5,0)