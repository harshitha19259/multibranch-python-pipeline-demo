def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        raise ValueError("Division by zero is not allowed")
    return a / b


if __name__ == "__main__":
    a = 10
    b = 0

    print("Add result:", add(a, b))
    print("Subtraction result:", subtract(a, b))
    print("Multiplication result:", multiply(a, b))

    try:
        print("Division result:", divide(a, b))
    except ValueError as e:
        print("Error:", e)
