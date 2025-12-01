from lib.report_length import *
def test_report_length_sentence():
    length = report_length("my name is nicole")
    assert length == "This string was 17 characters long."

def test_report_length_word():
    length = report_length("bubblegum")
    assert length == "This string was 9 characters long."