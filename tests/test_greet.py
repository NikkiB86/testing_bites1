from lib.greet import *

def test_greet():
    result = greet("nicole")
    assert result == "Hello, nicole!" 