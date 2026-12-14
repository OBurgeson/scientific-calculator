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

def test_modulo():
    assert calculator.modulo(10,3) == 1
    assert calculator.modulo(15,4 ) == 3
    assert calculator.modulo(20,5) == 0

def test_modulo_by_zero():
    with pytest.raises(ZeroDivisionError):
        calculator.modulo(10,0)

def test_power():
    assert calculator.power (2,3) == 8
    assert calculator.power (5,2) == 25
    assert calculator.power (10,0)  == 1
