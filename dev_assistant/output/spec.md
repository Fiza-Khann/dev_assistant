# Calculator Project
## Project Summary

Develop a basic calculator application in Python that performs arithmetic operations: addition, subtraction, multiplication, and division.

## Functional Requirements

1. The calculator should be able to perform addition, subtraction, multiplication, and division operations.
2. The calculator should accept two numbers as input and a mathematical operation as input.
3. The calculator should display the result of the operation.
4. The calculator should handle invalid operations (e.g., division by zero).

## Input/Output Contract

### Inputs

* `num1`: The first number
* `num2`: The second number
* `operation`: The mathematical operation to perform (one of: `add`, `subtract`, `multiply`, `divide`)

### Outputs

* `result`: The result of the operation

## Edge Cases

1. Division by zero: When the user attempts to divide by zero, the calculator should raise a `ZeroDivisionError`.
2. Invalid operation: When the user enters an invalid operation, the calculator should raise a `ValueError`.
3. Non-numeric input: When the user enters non-numeric input for either number, the calculator should raise a `TypeError`.
4. Zero input: When both numbers are zero, the calculator should return zero.
5. Negative numbers: The calculator should handle negative numbers correctly.

## Acceptance Criteria

1. The calculator correctly performs addition, subtraction, multiplication, and division operations.
2. The calculator raises a `ZeroDivisionError` when dividing by zero.
3. The calculator raises a `ValueError` when entering an invalid operation.
4. The calculator raises a `TypeError` when entering non-numeric input.
5. The calculator returns zero when both numbers are zero.