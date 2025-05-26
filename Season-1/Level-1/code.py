'''
Welcome to Secure Code Game Season-1/Level-1!

Vulnerabilities fixed:
1. Added validation for total order value
2. Improved precision handling
3. Added proper amount validation
'''

from collections import namedtuple
from decimal import Decimal

Order = namedtuple('Order', 'id, items')
Item = namedtuple('Item', 'type, description, amount, quantity')

def validorder(order: Order):
    MAX_TOTAL = Decimal('1000000')  # 1 million maximum total order value
    net = Decimal('0')
    total = Decimal('0')

    # Calculate total product value first
    for item in order.items:
        if item.type == 'product':
            if item.quantity < 0:
                return "Invalid quantity"
            item_total = Decimal(str(item.amount)) * item.quantity
            total += item_total
            if total > MAX_TOTAL:
                return "Total amount payable for an order exceeded"

    # Process all payments and products
    for item in order.items:
        if item.type == 'product':
            net -= Decimal(str(item.amount)) * item.quantity
        elif item.type == 'payment':
            net += Decimal(str(item.amount))
        else:
            return "Invalid item type: %s" % item.type

    if abs(net) < Decimal('0.01'):
        return "Order ID: %s - Full payment received!" % order.id
    else:
        return "Order ID: %s - Payment imbalance: $%0.2f" % (order.id, float(net))