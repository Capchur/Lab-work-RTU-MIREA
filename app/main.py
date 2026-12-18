def greet(name: str) -> str:
    return f"Hello, {name}!"

def multiply(a: int, b: int) -> int:
    return a * b

def add(a: int, b: int) -> int:
    return a + b

if __name__ == "__main__":
    print(greet("World"))
    print(f"2 + 2 = {add(2, 2)}")
