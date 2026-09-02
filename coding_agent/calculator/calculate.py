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

if __name__ == '__main__':
    # Example usage (this part might be replaced by how main.py calls calculate)
    print(calculate("add", 5, 3))
    print(calculate("log", 10))
    print(calculate("sqrt", 25))
