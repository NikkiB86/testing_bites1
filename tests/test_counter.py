from lib.counter import *
def test_counter():
    count_so_far = Counter()
    count_so_far.add(1)
    result = count_so_far.report()
    
    assert result == "Counted to 1 so far."