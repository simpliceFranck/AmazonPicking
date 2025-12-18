"""
Tests de cas limites couvrant :
- l'échec de recherche A* (aucun chemin possible)
- l'élagage dans PickingOptimizer (break sur coût excessif)
"""

from AmazonPicking.grid import Grid
from AmazonPicking.astar import AStar
from AmazonPicking.optimizer import PickingOptimizer


def test_astar_no_path_returns_inf_and_none():
    """
    Cas limite : aucun chemin possible entre start et goal.
    L'algorithme A* doit retourner (inf, None).
    """
    # Grille 3x3 complètement bloquée
    obstacles = {(x, y) for x in range(3) for y in range(3)}
    grid = Grid(3, 3, obstacles)

    astar = AStar(grid)

    start = (0, 0)
    goal = (2, 2)

    distance, path = astar.search(start, goal)

    assert distance == float("inf")
    assert path is None


def test_picking_optimizer_prunes_costly_permutations():
    """
    Vérifie que l'algorithme choisit la permutation la moins coûteuse
    lorsque certaines permutations deviennent rapidement trop chères.
    """
    class FakeDistanceCache:
        def get(self, a, b):
            # Distance très élevée vers (9,9)
            if b == (9, 9):
                return 100, []
            return 1, []

    class FakeOrder:
        depot = (0, 0)
        items = [(1, 0), (9, 9)]

    optimizer = PickingOptimizer(FakeDistanceCache())

    best_cost, best_order = optimizer.best_route(FakeOrder())

    # La meilleure permutation doit commencer par l'item peu coûteux
    assert best_order[0] == (1, 0)

    # Et son coût doit être inférieur à la permutation inverse
    assert best_cost < 200