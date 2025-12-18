"""
🎯 Couvre :
intégration complète
interactions entre modules
"""

from AmazonPicking.grid import Grid
from AmazonPicking.astar import AStar
from AmazonPicking.distance_cache import DistanceCache
from AmazonPicking.order import Order
from AmazonPicking.optimizer import PickingOptimizer

def test_full_pipeline():
    grid = Grid(width=20, height=20, obstacles={(5,5)})
    astar = AStar(grid)
    cache = DistanceCache(astar)
    optimizer = PickingOptimizer(cache)

    order = Order((0,0), [(3,3), (6,6)])
    cost, route = optimizer.best_route(order)

    assert cost > 0
    assert len(route) == 2