from lib.gratitudes import *

def gratitude_list():
    gratitude_string = Gratitudes()
    gratitude_string.add("life")
    assert gratitude_string.format() == "Be grateful for life"