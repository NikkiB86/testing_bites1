from lib.check_codeword import *

def test_check_codeword():
    result = check_codeword("horse")
    assert result == "Correct! Come in."

    result = check_codeword("house")
    assert result == "Close, but nope."

    result = check_codeword("grumble")
    assert result == "WRONG!"