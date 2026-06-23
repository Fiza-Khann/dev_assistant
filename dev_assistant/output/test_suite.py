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