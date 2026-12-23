# Scientific Calculator

A command-line scientific calculator built with Python. This project focuses on developing Python fundamentals through modular programming, input validation, exception handling, and automated testing.

## Features

- Addition
- Subtraction
- Multiplication
- Division with division-by-zero handling
- Modulo (remainder)
- Exponentiation
- Square roots with negative-input handling
- Continuous calculations within a single session
- Input validation for numbers and operations

## Project Structure

```text
scientific-calculator/
│
├── calculator.py       # Mathematical operation functions
├── main.py             # Command-line interface
├── test_calculator.py  # Automated test suite
└── README.md
```

## Requirements

- Python 3
- pytest

## Installation

Install pytest using pip:

```bash
python -m pip install pytest
```

## Running the Calculator

Run the following command from the project directory:

```bash
python main.py
```

Select an operation using either its name or symbol.

| Operation | Accepted Inputs |
|---|---|
| Addition | `add`, `+` |
| Subtraction | `subtract`, `-` |
| Multiplication | `multiply`, `*` |
| Division | `divide`, `/` |
| Modulo | `modulo`, `remainder`, `%` |
| Exponentiation | `power`, `**`, `^` |
| Square Root | `square root`, `sqrt` |

Enter the required number or numbers when prompted. Square root requires one input, while all other operations require two.

After each calculation, enter `q` to quit or another input to continue.

## Running the Tests

Run the automated test suite using:

```bash
python -m pytest
```

The test suite currently covers:

- Basic mathematical operations
- Division-by-zero handling
- Modulo-by-zero handling
- Exponentiation
- Square-root calculations
- Negative square-root input validation
- Command-line interaction for square roots

CLI testing uses pytest's `monkeypatch` and `capsys` fixtures to simulate user input and capture program output.

## What I Learned

- Writing and organizing Python functions
- Separating functionality into independent modules
- Using dictionaries to map operations to functions
- Implementing input validation with loops and exceptions
- Handling errors using `try` and `except`
- Writing parameterized tests with pytest
- Testing command-line applications using `monkeypatch` and `capsys`
- Using Git and GitHub for version control

## Future Improvements

- Expand automated CLI testing across all operations
- Improve input validation and error handling
- Add more advanced mathematical operations
- Continue refining the command-line interface
