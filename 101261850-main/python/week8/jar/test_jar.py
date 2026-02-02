from jar import Jar
import pytest

def test_init():
    jar = Jar(10)
    assert jar.capacity == 10
    assert jar.size == 0

    # Capacity must not be negative
    with pytest.raises(ValueError):
        Jar(-5)

def test_deposit():
    jar = Jar(5)
    jar.deposit(3)
    assert jar.size == 3
    assert str(jar) == "🍪🍪🍪"

    # Too many cookies → ValueError
    with pytest.raises(ValueError):
        jar.deposit(3)

def test_withdraw():
    jar = Jar(5)
    jar.deposit(4)
    jar.withdraw(2)
    assert jar.size == 2
    assert str(jar) == "🍪🍪"

    # Withdraw too many → ValueError
    with pytest.raises(ValueError):
        jar.withdraw(5)

def test_str():
    jar = Jar(4)
    assert str(jar) == ""
    jar.deposit(2)
    assert str(jar) == "🍪🍪"
    jar.deposit(2)
    assert str(jar) == "🍪🍪🍪🍪"
