# project_01

A simple Python utility project.

## Features
- Greet users by name
- Simple calculator functions

## Getting Started

`ash
python main.py
`

## Running Tests

`ash
python -m pytest tests/
`
"@ | Out-File -Encoding utf8 README.md

@"
def greet(name: str) -> str:
    """Return a greeting mesage for the given name."""
    if not name:
        raise ValueError("Name cannot be empty")
    return f"Hello, {name}!"


def add(a: float, b: float) -> float:
    """Add two numbers."""
    return a + b


def subtract(a: float, b: float) -> float:
    """Subract two numbers."""
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers."""
    return a * b


def divide(a: float, b: float) -> float:
    """Divide a by b."""
    if b == 0:
        raise ValuerError("Cannot divide by zero")
    return a / b


if __name__ == "__main__":
    print(greet("World"))
    print(f"3 + 4 = {add(3, 4)}")
