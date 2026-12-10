# app.py — Basic Calculator
# This file is used across all 4 Claude Code setup demos (Lecture 6.1)


def add(a: float, b: float) -> float:
    """Add two numbers.

    Args:
        a: The first number.
        b: The second number.

    Returns:
        The sum of a and b.
    """
    return a + b


def subtract(a: float, b: float) -> float:
    """Subtract one number from another.

    Args:
        a: The number to subtract from.
        b: The number to subtract.

    Returns:
        The result of a minus b.
    """
    return a - b


def multiply(a: float, b: float) -> float:
    """Multiply two numbers.

    Args:
        a: The first number.
        b: The second number.

    Returns:
        The product of a and b.
    """
    return a * b


def divide(a: float, b: float) -> float:
    """Divide one number by another.

    Args:
        a: The number to be divided (numerator).
        b: The number to divide by (denominator).

    Returns:
        The result of a divided by b.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("cannot divide by zero")
    return a / b


def modulus(a: float, b: float) -> float:
    """Find the remainder after dividing one number by another.

    Args:
        a: The number to be divided (dividend).
        b: The number to divide by (divisor).

    Returns:
        The remainder of a divided by b.

    Raises:
        ZeroDivisionError: If b is zero.
    """
    if b == 0:
        raise ZeroDivisionError("cannot find modulus with zero")
    return a % b


if __name__ == "__main__":
    print("Basic Calculator")
    print("----------------")
    print(f"10 + 5  = {add(10, 5)}")
    print(f"10 - 5  = {subtract(10, 5)}")
    print(f"10 * 5  = {multiply(10, 5)}")
    print(f"10 / 5  = {divide(10, 5)}")
    print(f"10 % 3  = {modulus(10, 3)}")
    try:
        print(f"10 / 0  = {divide(10, 0)}")
    except ZeroDivisionError as error:
        print(f"10 / 0  = Error: {error}")
