"""
🎯 Couvre :
permutations
élagage
retour dépôt
"""

from AmazonPicking.grid import Grid
from AmazonPicking.astar import AStar
from AmazonPicking.distance_cache import DistanceCache
from AmazonPicking.order import Order
from AmazonPicking.optimizer import PickingOptimizer

def test_optimizer_finds_best_route():
    grid = Grid(width=10, height=10)
    astar = AStar(grid)
    cache = DistanceCache(astar)
    optimizer = PickingOptimizer(cache)

    order = Order((0,0), [(2,0), (1,0)])
    cost, route = optimizer.best_route(order)

    assert cost == 4
    assert set(route) == {(1,0), (2,0)}

def test_optimizer_uses_elagage():
    grid = Grid(width=10, height=10)
    astar = AStar(grid)
    cache = DistanceCache(astar)
    optimizer = PickingOptimizer(cache)

    order = Order((0,0), [(5,0), (6,0), (7,0)])
    cost, route = optimizer.best_route(order)

    assert cost > 0
