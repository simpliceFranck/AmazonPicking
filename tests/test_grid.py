"""
🎯 Couvre :
limites de grille
obstacles
yield
"""

from AmazonPicking.grid import Grid

def test_is_valid_basic():
    grid = Grid(width=5, height=5)
    assert grid.is_valid(0, 0)
    assert not grid.is_valid(-1, 0)
    assert not grid.is_valid(5, 5)

def test_is_valid_with_obstacles():
    grid = Grid(obstacles={(1, 1)})
    assert not grid.is_valid(1, 1)

def test_neighbors():
    grid = Grid(width=3, height=3, obstacles={(1, 1)})
    neighbors = list(grid.neighbors(0, 0))
    assert ((1, 0), 1) in neighbors
    assert ((0, 1), 1) in neighbors