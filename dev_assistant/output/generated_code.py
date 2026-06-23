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
    if operation == 'add':
        return add(num1, num2)
    elif operation == 'subtract':
        return subtract(num1, num2)
    elif operation == 'multiply':
        return multiply(num1, num2)
    elif operation == 'divide':
        return divide(num1, num2)
    else:
        raise ValueError("Invalid operation")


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

This code defines four functions for basic arithmetic operations: `add`, `subtract`, `multiply`, and `divide`. The `calculate` function takes two numbers and an operation as input and returns the result of the operation. The `main` function demonstrates how to use the calculator by prompting the user for input and displaying the result.

The code includes type hints and docstrings to make it easy to understand and use. It also includes error handling to catch and display any exceptions that may occur during execution.