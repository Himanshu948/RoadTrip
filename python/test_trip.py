import unittest
import math

from trip import estimate


class TripTests(unittest.TestCase):
    def test_example(self):
        self.assertEqual(estimate(360, 18, 102, 4), (20, 2040, 510))

    def test_solo(self):
        self.assertEqual(estimate(75, 10, 100, 1), (7.5, 750, 750))

    def test_fractional_price(self):
        self.assertAlmostEqual(estimate(150, 12, 99.5, 2)[2], 621.875)

    def test_invalid_inputs(self):
        for args in [(0, 1, 1, 1), (1, 0, 1, 1), (1, 1, -1, 1),
                     (1, 1, 1, 0), (1, 1, 1, 1.5),
                     (1, 1, 1, True), (math.nan, 1, 1, 1),
                     (1, math.inf, 1, 1), (1, 1, -math.inf, 1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                estimate(*args)


if __name__ == "__main__":
    unittest.main()
