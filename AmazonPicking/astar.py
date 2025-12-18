from heapq import heappush, heappop

# Rôle : répond à la question comment aller de A à B ?
class AStar:
    """Pathfinding A* optimisé pour déplacement humain."""

    def __init__(self, grid):
        self.grid = grid

    @staticmethod
    def heuristic(a, b):
        return abs(a[0]-b[0]) + abs(a[1]-b[1])

    def search(self, start, goal):
        open_heap = []
        heappush(open_heap, (0, start))

        open_set = {start: 0}
        parents = {start: None}
        closed = set()

        while open_heap:
            f, current = heappop(open_heap)

            if current in closed:
                continue

            if current == goal:
                return open_set[current], self._rebuild(parents, current)

            closed.add(current)

            for neighbor, cost in self.grid.neighbors(*current):
                g_new = open_set[current] + cost

                if neighbor not in open_set or g_new < open_set[neighbor]:
                    open_set[neighbor] = g_new
                    parents[neighbor] = current
                    f_new = g_new + self.heuristic(neighbor, goal)
                    heappush(open_heap, (f_new, neighbor))

        return float('inf'), None

    @staticmethod
    def _rebuild(parents, node):
        path = []
        while node:
            path.append(node)
            node = parents[node]
        return list(reversed(path))