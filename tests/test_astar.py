"""
🎯 Couvre :
succès
détour
échec total
"""

from AmazonPicking.grid import Grid
from AmazonPicking.astar import AStar

def test_astar_simple_path():
    grid = Grid(width=5, height=5)
    astar = AStar(grid)
    dist, path = astar.search((0, 0), (2, 0))

    assert dist == 2
    assert path == [(0, 0), (1, 0), (2, 0)]

def test_astar_blocked_path():
    grid = Grid(width=3, height=3, obstacles={(1, 0)})
    astar = AStar(grid)
    dist, path = astar.search((0, 0), (2, 0))

    assert dist > 2
    assert path is not None

def test_astar_no_path():
    grid = Grid(width=3, height=3, obstacles={(1,0),(1,1),(1,2)})
    astar = AStar(grid)
    dist, path = astar.search((0, 0), (2, 0))

    assert dist == float("inf")
    assert path is None