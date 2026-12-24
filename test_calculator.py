import pytest
import calculator
import main

@pytest.mark.parametrize("a,b,expected", [
    (2,3,5),
    (10,5,15),
    (-2,2,0),
])
def test_add(a,b,expected):
    assert calculator.add(a,b) == expected

def test_subtract():
    assert calculator.subtract(5,3) == 2
    assert calculator.subtract(-5,3) == -8

def test_multiply(): 
    assert calculator.multiply(5,3) == 15
    assert calculator.multiply(-5,3) == -15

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
        calculator.modulo(10,0) == 1

def test_power():
    assert calculator.power (2,3) == 8
    assert calculator.power (5,2) == 25
    assert calculator.power (10,0)  == 1
    assert calculator.power (2,-2) == .25

def test_square_root_negative():
    with pytest.raises(ValueError):
        calculator.square_root(-9)

def test_square_root():
    assert calculator.square_root(100) == 10
    assert calculator.square_root(0) == 0
    assert calculator.square_root(2) == pytest.approx(1.4142, abs = 0.00002)

def test_cli_square_root(monkeypatch,capsys):
    inputs =iter(["sqrt", "25", "q"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt:next(inputs)
    )
    main.main()
    captured = capsys.readouterr()

    assert "5.0" in captured.out

def test_cli_invalid_operation(monkeypatch,capsys):
    inputs = iter(["beef", "+", "12","39","q"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt:next(inputs)
    )
    main.main()
    captured = capsys.readouterr()

    assert "51" in captured.out
    assert "Invalid input. Please input valid operation" in captured.out


def test_cli_invalid_number(monkeypatch,capsys):
    inputs = iter(["+","hello","12","39","q"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt:next(inputs)
    )
    main.main()
    captured = capsys.readouterr()

    assert "51" in captured.out
    assert "Invalid input. Please input a number." in captured.out

def test_cli_division_by_zero(monkeypatch,capsys):
    inputs = iter(["divide","10","0","q"])

    monkeypatch.setattr(
        "builtins.input",
        lambda promp:next(inputs)
    )
    main.main()
    captured = capsys.readouterr()

    assert "Cannot divide by zero" in captured.out