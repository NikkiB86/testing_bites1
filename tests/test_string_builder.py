from lib.string_builder import *

def test_string_builder():
    name = StringBuilder()
    name.add("hey")

    assert name.output() == "hey"

def test_string_builder_size():
    name = StringBuilder()
    name.add("hey")

    assert name.size() == 3

