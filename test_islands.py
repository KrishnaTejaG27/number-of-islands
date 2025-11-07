import copy
from islands import num_islands

def test_basic():
    grid = [
      ["1","1","0","0","0"],
      ["1","1","0","0","0"],
      ["0","0","1","0","0"],
      ["0","0","0","1","1"]
    ]
    assert num_islands(copy.deepcopy(grid)) == 3

def test_single_and_empty():
    assert num_islands([["1"]]) == 1
    assert num_islands([]) == 0

def test_no_islands():
    assert num_islands([["0","0"],["0","0"]]) == 0

def test_separated_ones():
    g = [
        ["1","0","1"],
        ["0","1","0"],
        ["1","0","1"]
    ]
    assert num_islands(copy.deepcopy(g)) == 5
