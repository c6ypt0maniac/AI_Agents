import math

def calculate(operation, num1, num2=None):
    if operation == "add":
        return num1 + num2
    elif operation == "subtract":
        return num1 - num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "divide":
        if num2 == 0:
            return "Error: Division by zero"
        return num1 / num2
    elif operation == "log":
        if num1 <= 0:
            return "Error: Logarithm undefined for non-positive numbers"
        return math.log(num1)
    elif operation == "sqrt":
        if num1 < 0:
            return "Error: Square root of negative number"
        return math.sqrt(num1)
    else:
        return "Error: Invalid operation"

def derivative_polynomial(coefficients):
    """
    Calculates the derivative of a polynomial.
    The polynomial is represented by a list of coefficients,
    where coefficients[i] is the coefficient of x^i.
    For example, [1, 2, 3] represents 3x^2 + 2x + 1.
    Returns a new list of coefficients for the derivative.
    """
    if not coefficients or len(coefficients) == 1: # Derivative of a constant is 0
        return [0]
    
    derivative_coeffs = []
    for i in range(1, len(coefficients)):
        derivative_coeffs.append(i * coefficients[i])
    return derivative_coeffs

if __name__ == '__main__':
    # Example usage (this part might be replaced by how main.py calls calculate)
    print(calculate("add", 5, 3))
    print(calculate("log", 10))
    print(calculate("sqrt", 25))
    
    # Example usage for derivative_polynomial
    # f(x) = 3x^2 + 2x + 1, coefficients = [1, 2, 3]
    print(f"Derivative of [1, 2, 3]: {derivative_polynomial([1, 2, 3])}") # Expected: [2, 6] (6x + 2)
    # f(x) = 5x^3 + 4x, coefficients = [0, 4, 0, 5]
    print(f"Derivative of [0, 4, 0, 5]: {derivative_polynomial([0, 4, 0, 5])}") # Expected: [4, 0, 15] (15x^2 + 4)
    # f(x) = 7, coefficients = [7]
    print(f"Derivative of [7]: {derivative_polynomial([7])}") # Expected: [0]
    # f(x) = 0, coefficients = []
    print(f"Derivative of []: {derivative_polynomial([])}") # Expected: [0]
    # f(x) = x, coefficients = [0, 1]
    print(f"Derivative of [0, 1]: {derivative_polynomial([0, 1])}") # Expected: [1]
