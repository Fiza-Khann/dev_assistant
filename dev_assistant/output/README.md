# Calculator Project
## Project Summary

Develop a basic calculator application in Python that performs arithmetic operations: addition, subtraction, multiplication, and division.

## Features

* Performs addition, subtraction, multiplication, and division operations
* Accepts two numbers as input and a mathematical operation as input
* Displays the result of the operation
* Handles invalid operations (e.g., division by zero)
* Handles non-numeric input
* Handles zero input
* Handles negative numbers

## Installation Steps

1. Clone the repository using `git clone https://github.com/your-username/calculator.git`
2. Navigate to the project directory using `cd calculator`
3. Install the required dependencies using `pip install -r requirements.txt`
4. Run the calculator using `python calculator.py`

## Usage Example

1. Run the calculator using `python calculator.py`
2. Enter the first number: `5`
3. Enter the second number: `3`
4. Enter the operation: `add`
5. The result will be displayed: `8`

## Known Limitations

* The calculator does not handle complex numbers
* The calculator does not handle very large numbers
* The calculator does not handle very small numbers

## Code

```python
# calculator.py

def add(num1: float, num2: float) -> float:
    """
    Adds two numbers.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.

    Returns:
        float: The sum of num1 and num2.
    """
    return num1 + num2


def subtract(num1: float, num2: float) -> float:
    """
    Subtracts num2 from num1.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.

    Returns:
        float: The difference of num1 and num2.
    """
    return num1 - num2


def multiply(num1: float, num2: float) -> float:
    """
    Multiplies two numbers.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.

    Returns:
        float: The product of num1 and num2.
    """
    return num1 * num2


def divide(num1: float, num2: float) -> float:
    """
    Divides num1 by num2.

    Args:
        num1 (float): The dividend.
        num2 (float): The divisor.

    Returns:
        float: The quotient of num1 and num2.

    Raises:
        ZeroDivisionError: If num2 is zero.
    """
    if num2 == 0:
        raise ZeroDivisionError("Cannot divide by zero")
    return num1 / num2


def calculate(num1: float, num2: float, operation: str) -> float:
    """
    Performs a mathematical operation on two numbers.

    Args:
        num1 (float): The first number.
        num2 (float): The second number.
        operation (str): The mathematical operation to perform (one of: 'add', 'subtract', 'multiply', 'divide').

    Returns:
        float: The result of the operation.

    Raises:
        ValueError: If the operation is invalid.
        TypeError: If num1 or num2 is not a number.
        ZeroDivisionError: If dividing by zero.
    """
    operations = {
        'add': add,
        'subtract': subtract,
        'multiply': multiply,
        'divide': divide
    }
    if operation not in operations:
        raise ValueError("Invalid operation")
    return operations[operation](num1, num2)


def main() -> None:
    """
    Demonstrates how to use the calculator.
    """
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
        operation = input("Enter the operation (add, subtract, multiply, divide): ")
        result = calculate(num1, num2, operation)
        print(f"The result is: {result}")
    except ValueError as e:
        print(f"Error: {e}")
    except ZeroDivisionError as e:
        print(f"Error: {e}")
    except TypeError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
```

## Test Suite

```python
# test_calculator.py

import pytest
from calculator import add, subtract, multiply, divide, calculate

class TestCalculator:
    def test_add_happy_path(self):
        """Test addition with two positive numbers."""
        result = add(5, 3)
        assert result == 8

    def test_add_edge_case(self):
        """Test addition with two negative numbers."""
        result = add(-5, -3)
        assert result == -8

    def test_add_invalid_input(self):
        """Test addition with non-numeric input."""
        with pytest.raises(TypeError):
            add('a', 3)

    def test_subtract_happy_path(self):
        """Test subtraction with two positive numbers."""
        result = subtract(5, 3)
        assert result == 2

    def test_subtract_edge_case(self):
        """Test subtraction with two negative numbers."""
        result = subtract(-5, -3)
        assert result == -2

    def test_subtract_invalid_input(self):
        """Test subtraction with non-numeric input."""
        with pytest.raises(TypeError):
            subtract('a', 3)

    def test_multiply_happy_path(self):
        """Test multiplication with two positive numbers."""
        result = multiply(5, 3)
        assert result == 15

    def test_multiply_edge_case(self):
        """Test multiplication with two negative numbers."""
        result = multiply(-5, -3)
        assert result == 15

    def test_multiply_invalid_input(self):
        """Test multiplication with non-numeric input."""
        with pytest.raises(TypeError):
            multiply('a', 3)

    def test_divide_happy_path(self):
        """Test division with two positive numbers."""
        result = divide(5, 3)
        assert result == 1.6666666666666667

    def test_divide_edge_case(self):
        """Test division with two negative numbers."""
        result = divide(-5, -3)
        assert result == 1.6666666666666667

    def test_divide_invalid_input(self):
        """Test division with non-numeric input."""
        with pytest.raises(TypeError):
            divide('a', 3)

    def test_divide_by_zero(self):
        """Test division by zero."""
        with pytest.raises(ZeroDivisionError):
            divide(5, 0)

    def test_invalid_operation(self):
        """Test invalid operation."""
        with pytest.raises(ValueError):
            calculate(5, 3, 'invalid')

    def test_zero_input(self):
        """Test both numbers are zero."""
        result = calculate(0, 0, 'add')
        assert result == 0

    def test_negative_numbers(self):
        """Test negative numbers."""
        result = calculate(-5, 3, 'add')
        assert result == -2

    def test_calculate_happy_path(self):
        """Test calculate function with two positive numbers."""
        result = calculate(5, 3, 'add')
        assert result == 8

    def test_calculate_edge_case(self):
        """Test calculate function with two negative numbers."""
        result = calculate(-5, -3, 'add')
        assert result == -8

    def test_calculate_invalid_input(self):
        """Test calculate function with non-numeric input."""
        with pytest.raises(TypeError):
            calculate('a', 3, 'add')

    def test_calculate_invalid_operation(self):
        """Test calculate function with invalid operation."""
        with pytest.raises(ValueError):
            calculate(5, 3, 'invalid')
```

This test suite covers the following scenarios:

- Happy path: Test addition, subtraction, multiplication, and division with two positive numbers.
- Edge cases: Test addition, subtraction, multiplication, and division with two negative numbers, non-numeric input, and division by zero.
- Invalid input: Test calculate function with non-numeric input and invalid operation.
- Zero input: Test both numbers are zero.
- Negative numbers: Test negative numbers.

Each test case has a descriptive name and uses the `assert` statement to verify the expected result. The `with pytest.raises` statement is used to test for expected exceptions.