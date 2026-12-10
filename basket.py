"""Basket domain logic; prices are represented as integer minor units."""
class Basket:
    def __init__(self):
        self._items = {}

    def add(self, sku, price, quantity=1):
        if not isinstance(sku, str) or not sku.strip():
            raise ValueError("SKU must be non-empty")
        if type(price) is not int or price < 0 or type(quantity) is not int or quantity <= 0:
            raise ValueError("Invalid price or quantity")
        if sku in self._items:
            old_price, old_qty = self._items[sku]
            if old_price != price:
                raise ValueError("Price changed for existing item")
            quantity += old_qty
        self._items[sku] = (price, quantity)

    def remove(self, sku):
        if sku not in self._items:
            raise KeyError(sku)
        del self._items[sku]

    def quantity(self, sku):
        return self._items.get(sku, (0, 0))[1]

    def total(self):
        return sum(price * quantity for price, quantity in self._items.values())
