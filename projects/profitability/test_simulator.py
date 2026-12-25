import unittest
from simulator import cents, money, scenario, units_needed


class ProfitTests(unittest.TestCase):
    def test_preserve_profit(self):
        fixed, target = cents("100000"), cents("20000")
        required = units_needed(cents("110"), fixed + target)
        self.assertEqual(required, 1091)
        self.assertEqual(scenario(26000, 15000, fixed, required)[2], cents("20010"))
        self.assertEqual(scenario(26000, 15000, fixed, required - 1)[2], cents("19900"))

    def test_target_boundaries(self):
        self.assertEqual(units_needed(100, 300), 3)
        self.assertEqual(units_needed(0, 0), 0)
        self.assertIsNone(units_needed(-1, 100))

    def test_base_case(self):
        self.assertEqual(scenario(25000, 15000, 10000000, 1200),
                         (10000, 1000, 2000000))

    def test_round_up(self):
        self.assertEqual(scenario(50, 20, 100, 4), (30, 4, 20))
        self.assertLess(scenario(50, 20, 100, 3)[2], 0)

    def test_no_contribution(self):
        for price in (90, 100):
            self.assertIsNone(scenario(price, 100, 300, 10)[1])

    def test_zero_fixed(self):
        self.assertEqual(scenario(100, 80, 0, 0), (20, 0, 0))

    def test_money(self):
        self.assertEqual(cents("10.1"), 1010)
        self.assertEqual(money(-5), "-0.05")

    def test_invalid(self):
        for value in ("-1", "3.456", "nan", "", "2.3."):
            with self.assertRaises(ValueError):
                cents(value)
        with self.assertRaises(ValueError):
            scenario(10, 5, 5, -1)


if __name__ == "__main__":
    unittest.main()
