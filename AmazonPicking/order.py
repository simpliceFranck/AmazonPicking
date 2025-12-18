# Rôle : répond à la question que doit-on picker ?
class Order:
    """Commande Amazon (dépôt + articles)."""

    def __init__(self, depot, items):
        self.depot = depot
        self.items = items