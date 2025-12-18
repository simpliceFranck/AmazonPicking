# Rôle : répond à la question ai-je déjà calculé cette distance ?
class DistanceCache:
    """Stocke les distances A* pour éviter les recalculs."""

    def __init__(self, astar):
        self.astar = astar
        self.cache = {}

    def get(self, a, b):
        key = tuple(sorted((a, b)))
        if key not in self.cache:
            self.cache[key] = self.astar.search(a, b)
        return self.cache[key]