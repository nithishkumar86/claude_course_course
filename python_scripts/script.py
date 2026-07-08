def greet(name):
    """A simple greeting function."""
    return f"Hello, {name}! Welcome to Python."


def add_numbers(a, b):
    """Add two numbers and return the result."""
    return a + b


if __name__ == "__main__":
    # Test the functions
    print(greet("Alice"))
    print(f"5 + 3 = {add_numbers(5, 3)}")
