# Scientific Calculator

**Version 1.0 — Complete**

A command-line scientific calculator developed in Python. This project demonstrates modular programming, input validation, exception handling, and automated testing.

## Features

- **Addition** — Adds two numbers.
- **Subtraction** — Subtracts one number from another.
- **Multiplication** — Multiplies two numbers.
- **Division** — Divides two numbers with division-by-zero handling.
- **Modulo** — Calculates the remainder of division.
- **Exponentiation** — Raises a number to a specified power.
- **Square Root** — Calculates square roots and handles negative inputs.
- **Continuous Operation** — Performs multiple calculations within one session.
- **Input Validation** — Handles invalid numerical and operation inputs.

## Project Structure

```text
scientific-calculator/
│
├── calculator.py       # Mathematical operations
├── main.py             # Command-line interface
├── test_calculator.py  # Automated test suite
└── README.md
```

## Requirements

- Python 3
- pytest

## Installation

Install pytest:

```bash
python -m pip install pytest
```

## Running the Calculator

From the project directory, execute:

```bash
python main.py
```

### Supported Operations

| Operation | Accepted Inputs |
|---|---|
| Addition | `add`, `+` |
| Subtraction | `subtract`, `-` |
| Multiplication | `multiply`, `*` |
| Division | `divide`, `/` |
| Modulo | `modulo`, `remainder`, `%` |
| Exponentiation | `power`, `**`, `^` |
| Square Root | `square root`, `sqrt` |

The calculator prompts for the required numerical inputs and displays the result.

After each calculation, enter `q` to quit or another input to continue.

## Automated Testing

This project uses pytest for automated testing.

Run the complete test suite:

```bash
python -m pytest
```

### Testing Coverage

The test suite includes:

- Mathematical accuracy across all operations
- Positive and negative numerical inputs
- Division-by-zero exceptions
- Modulo-by-zero exceptions
- Negative square-root handling
- Floating-point approximation testing
- Invalid operation handling
- Invalid numerical input handling
- Command-line interaction testing

### Testing Techniques

- **Parameterized Testing:** Uses `pytest.mark.parametrize` to test multiple input combinations.
- **Exception Testing:** Uses `pytest.raises` to verify expected errors.
- **Input Simulation:** Uses pytest's `monkeypatch` fixture to simulate user input.
- **Output Capture:** Uses pytest's `capsys` fixture to inspect command-line output.

## Technical Concepts Demonstrated

- Modular programming and separation of concerns
- Python functions and dictionaries
- Function references and operation mapping
- Loops and conditional logic
- Exception handling with `try` and `except`
- Input validation
- Automated testing with pytest
- CLI testing and test fixtures
- Git and GitHub version control

## Development Roadmap

### Version 1.0 — Complete

- [x] Implement core mathematical operations
- [x] Implement command-line interface
- [x] Add continuous calculation functionality
- [x] Implement input validation
- [x] Implement exception handling
- [x] Develop automated mathematical tests
- [x] Develop automated CLI tests
- [x] Debug and finalize Version 1.0

### Future Development

Potential improvements for future versions:

- Expand mathematical functionality
- Improve code organization and maintainability
- Expand edge-case testing
- Explore more advanced Python concepts
- Improve the command-line experience

---

**Project Status:** Version 1.0 Complete