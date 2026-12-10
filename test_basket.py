import unittest
from basket import Basket

class BasketTests(unittest.TestCase):
    def setUp(self): self.basket = Basket()
    def test_empty_total(self): self.assertEqual(self.basket.total(), 0)
    def test_add(self):
        self.basket.add("A", 125, 2)
        self.assertEqual(self.basket.total(), 250)
    def test_repeat_add(self):
        self.basket.add("A", 125)
        self.basket.add("A", 125, 3)
        self.assertEqual(self.basket.quantity("A"), 4)
    def test_multiple_products(self):
        self.basket.add("A", 125)
        self.basket.add("B", 300, 2)
        self.assertEqual(self.basket.total(), 725)
    def test_remove(self):
        self.basket.add("A", 125)
        self.basket.remove("A")
        self.assertEqual(self.basket.total(), 0)
    def test_unknown_remove(self):
        with self.assertRaises(KeyError): self.basket.remove("missing")
    def test_invalid_input(self):
        for args in [("", 10, 1), ("A", -1, 1), ("A", 10, 0), ("A", 10, 1.5), ("A", True, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError): self.basket.add(*args)
        self.assertEqual(self.basket.total(), 0)
    def test_free_item(self):
        self.basket.add("A", 0)
        self.assertEqual(self.basket.total(), 0)
        self.assertEqual(self.basket.quantity("A"), 1)
    def test_price_change(self):
        self.basket.add("A", 100)
        with self.assertRaises(ValueError): self.basket.add("A", 200)
        self.assertEqual(self.basket.total(), 100)

if __name__ == "__main__": unittest.main()
