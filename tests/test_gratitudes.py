from lib.gratitudes import *

def test_gratitude_list():
    gratitude_string = Gratitudes()
    gratitude_string.add("life")
    assert gratitude_string.format() == "Be grateful for: life"

def gratitude_list():
    gratitude_string = Gratitudes()
    gratitude_string.add(["life" "food"])
    assert gratitude_string.format() == "Be grateful for: life, food"