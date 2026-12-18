from app.main import greet, add, multiply

def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(0, 5) == 0

def test_greet():
    assert greet("Nikita") == "Hello, Nikita!"

def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
