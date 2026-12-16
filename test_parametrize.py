
import pytest

# 1. Basic Example
@pytest.mark.parametrize("username", ["Pratheeksha", "aditi", "pooja"])
def test_basic_login(username):
    print("Login with username:", username)
    assert username != ""


# 2. Multiple Parameters
@pytest.mark.parametrize("username, password", [
    ("admin", "admin123"),
    ("user1", "user123"),
    ("test", "test123")
])
def test_multiple_login(username, password):
    print("Username:", username)
    print("Password:", password)

    assert username != ""
    assert password != ""


# 3. Practical Task – Addition Testing
@pytest.mark.parametrize("a, b, expected", [
    (10, 20, 30),
    (5, 5, 10),
    (2, 3, 5),
    (10, 5, 15)
])
def test_addition(a, b, expected):
    assert a + b == expected
