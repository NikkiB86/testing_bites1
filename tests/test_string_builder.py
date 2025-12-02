from lib.string_builder import *

def string_builder():
    name = StringBuilder("Nicole")
    name.add("hey")
    name.size(10)
    result = name.output

    assert result == 22
