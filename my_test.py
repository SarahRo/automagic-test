from my_code import HelloWorld
import pytest
def test_hello():
    with pytest.raises(ValueError):
        HelloWorld("John123")  # Invalid name with numbers