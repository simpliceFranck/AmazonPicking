"""
amazon_picker/
│
├── grid.py           → Entrepôt + obstacles
├── astar.py          → A* humain optimisé
├── distance_cache.py → Mémoire des distances
├── order.py          → Commandes Amazon
├── optimizer.py      → Optimisation du picking
└── main.py           → Scénarios réels
"""

from grid import Grid
from astar import AStar
from distance_cache import DistanceCache
from order import Order
from optimizer import PickingOptimizer

if __name__ == '__main__':
    # Obstacles (rayonnages)
    obstacles = {(x, 50) for x in range(20, 80)}
    obstacles |= {(40, y) for y in range(10, 90)}

    grid = Grid(obstacles=obstacles)
    astar = AStar(grid)
    cache = DistanceCache(astar)

    depot = (0, 0)

    orders = [
        Order(depot, [(10,10),(20,5),(30,40),(15,25)]),
        Order(depot, [(60,10),(70,80),(80,20),(90,90),(5,70)]),
    ]

    optimizer = PickingOptimizer(cache)

    for i, order in enumerate(orders, 1):
        cost, route = optimizer.best_route(order)
        print(f"Commande {i} → distance minimale = {cost}")
        print(f"Ordre optimal : {route}\n")