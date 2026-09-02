
import math

def quadratic_formula(a, b, c):
    """
    Calculates the roots of a quadratic equation using the quadratic formula.
    The formula is: x = (-b ± sqrt(b^2 - 4ac)) / 2a

    Args:
        a (float): Coefficient of x^2
        b (float Performs a GET request to a URL and returns the response as a string.
        c (float): Constant term

    Returns:
        tuple: A tuple containing the two roots (x1, x2). Returns a single root
               if the discriminant is zero. Returns a message if roots are imaginary.
    """
    discriminant = (b**2) - 4*(a*c)

    if discriminant > 0:
        x1 = (-b - math.sqrt(discriminant)) / (2*a)
        x2 = (-b + math.sqrt(discriminant)) / (2*a)
        return x1, x2
    elif discriminant == 0:
        x = -b / (2*a)
        return x
    else:
        return "No real roots (imaginary roots)"

if __name__ == "__main__":
    # Example usage
    print("Example 1: x^2 - 5x + 6 = 0")
    roots = quadratic_formula(1, -5, 6)
    print(f"Roots: {roots}")

    print("\nExample 2: x^2 + 4x + 4 = 0")
    roots = quadratic_formula(1, 4, 4)
    print(f"Roots: {roots}")

    print("\nExample 3: x^2 + 2x + 5 = 0")
    roots = quadratic_formula(1, 2, 5)
    print(f"Roots: {roots}")
