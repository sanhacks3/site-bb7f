import unittest

from spread import spread


class SpreadTest(unittest.TestCase):
    def test_empty_list_returns_none(self):
        self.assertIsNone(spread([]))

    def test_single_item_returns_zero(self):
        self.assertEqual(spread([5]), 0)

    def test_multiple_items(self):
        self.assertEqual(spread([3, 10, -2, 7]), 12)


if __name__ == "__main__":
    unittest.main()
