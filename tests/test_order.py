"""
🎯 Couvre :
constructeur simple
"""

from AmazonPicking.order import Order

def test_order_creation():
    depot = (0, 0)
    items = [(1,1), (2,2)]
    order = Order(depot, items)

    assert order.depot == depot
    assert order.items == items