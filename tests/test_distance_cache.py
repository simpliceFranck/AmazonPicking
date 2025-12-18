"""
🎯 Couvre :
sorted((a, b))
cache hit
cache miss
"""

from AmazonPicking.grid import Grid
from AmazonPicking.astar import AStar
from AmazonPicking.distance_cache import DistanceCache

def test_distance_cache_stores_and_reuses():
    grid = Grid(width=5, height=5)
    astar = AStar(grid)
    cache = DistanceCache(astar)

    d1, _ = cache.get((0,0), (2,0))
    d2, _ = cache.get((2,0), (0,0))

    assert d1 == d2
    assert len(cache.cache) == 1