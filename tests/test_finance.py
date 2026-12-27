import unittest

from finance import (
    simple_interest,
    compound_interest,
    future_value,
    present_value,
    inflation_adjusted_value,
    real_return,
    recurring_contribution,
    investment_growth,
    validate_inputs
)


class TestFinance(unittest.TestCase):

    def test_simple_interest(self):
        self.assertAlmostEqual(simple_interest(10000, 8, 5), 4000, places=2)

    def test_compound_interest(self):
        self.assertAlmostEqual(compound_interest(10000, 8, 5, 1), 4693.28, places=2)

    def test_future_value(self):
        self.assertAlmostEqual(future_value(10000, 8, 5), 14693.28, places=2)

    def test_present_value(self):
        fv = future_value(10000, 8, 5)
        self.assertAlmostEqual(present_value(fv, 8, 5), 10000, places=2)

    def test_inflation(self):
        self.assertAlmostEqual(
            inflation_adjusted_value(future_value(10000, 8, 5), 5, 5),
            11512.57, places=2
        )

    def test_real_return(self):
        self.assertAlmostEqual(real_return(8, 5), 2.86, places=2)

    def test_recurring_contribution(self):
        self.assertAlmostEqual(recurring_contribution(1000, 12, 5), 81669.67, places=2)

    def test_zero_interest(self):
        self.assertEqual(recurring_contribution(1000, 0, 5), 60000)

    def test_investment_growth(self):
        growth = investment_growth(10000, 8, 5, 5)
        self.assertEqual(len(growth), 6)
        self.assertAlmostEqual(growth[-1]["nominal"], 14693.28, places=2)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):
            validate_inputs(-10000, 8, 5)


if __name__ == "__main__":
    unittest.main()