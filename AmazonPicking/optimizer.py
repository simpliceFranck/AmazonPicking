from itertools import permutations

# Rôle : répond à la question dans quel ordre ?
class PickingOptimizer:
    """Optimise l'ordre de picking avec élagage."""

    def __init__(self, distance_cache):
        self.distances = distance_cache

    def best_route(self, order):
        best_cost = float('inf')
        best_order = None

        for perm in permutations(order.items):
            cost = 0
            current = order.depot

            for item in perm:
                d, _ = self.distances.get(current, item)
                cost += d
                if cost >= best_cost:
                    break
                current = item

            d_back, _ = self.distances.get(current, order.depot)
            cost += d_back

            if cost < best_cost:
                best_cost = cost
                best_order = perm

        return best_cost, best_order