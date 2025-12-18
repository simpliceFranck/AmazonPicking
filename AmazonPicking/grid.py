# Rôle : où peut-on marcher ?
class Grid:
    """Représente l'entrepôt (100x100) avec obstacles."""

    def __init__(self, width=100, height=100, obstacles=None):
        self.width = width
        self.height = height
        self.obstacles = obstacles if obstacles else set()

    def is_valid(self, x, y):
        return 0 <= x < self.width and 0 <= y < self.height and (x, y) not in self.obstacles

    def neighbors(self, x, y):
        for dx, dy in [(1,0),(-1,0),(0,1),(0,-1)]:  # humain
            nx, ny = x+dx, y+dy
            if self.is_valid(nx, ny):
                yield (nx, ny), 1