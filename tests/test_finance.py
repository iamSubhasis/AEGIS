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


    def test_negative_principal(self):
        with self.assertRaises(ValueError):
            future_value(-10000, 8, 5)

    def test_negative_duration(self):
        with self.assertRaises(ValueError):
            present_value(10000, 8, -5)

    def test_invalid_frequency(self):
        for frequency in (0, -1, 1.5):
            with self.assertRaises(ValueError):
                compound_interest(10000, 8, 5, frequency)

    def test_invalid_rate(self):
        with self.assertRaises(ValueError):
            future_value(10000, -100, 5)

    def test_invalid_inflation(self):
        with self.assertRaises(ValueError):
            real_return(8, -100)

    def test_non_finite_inputs(self):
        for value in (float("nan"), float("inf"), float("-inf")):
            with self.assertRaises(ValueError):
                future_value(value, 8, 5)

    def test_zero_duration(self):
        self.assertEqual(future_value(10000, 8, 0), 10000)

    def test_zero_principal(self):
        self.assertEqual(future_value(0, 8, 5), 0)

    def test_negative_return(self):
        self.assertAlmostEqual(
            future_value(10000, -10, 2), 8100, places=2
        )

    def test_fractional_growth_duration(self):
        with self.assertRaises(ValueError):
            investment_growth(10000, 8, 2.5)

    def test_fractional_contribution_period(self):
        with self.assertRaises(ValueError):
            recurring_contribution(1000, 8, 0.1, 12)

    def test_monthly_compounding(self):
        self.assertAlmostEqual(
            future_value(10000, 12, 1, 12),
            11268.25,
            places=2
        )
    def test_unsupported_input_types(self):
        for value in ("10000", None, True, [], {}):
            with self.assertRaises(ValueError):
                future_value(value, 8, 5)

    def test_very_small_interest_rate(self):
        result = recurring_contribution(1000, 1e-12, 5)
        self.assertAlmostEqual(result, 60000, places=6)

    def test_fractional_year_contribution(self):
        result = recurring_contribution(1000, 0, 0.5)
        self.assertEqual(result, 6000)

    def test_negative_contribution_return(self):
        result = recurring_contribution(1000, -12, 1)
        self.assertAlmostEqual(result, 11361.51, places=2)

    def test_zero_contribution(self):
        self.assertEqual(recurring_contribution(0, 8, 5), 0)

    def test_zero_contribution_duration(self):
        self.assertEqual(recurring_contribution(1000, 8, 0), 0)

    def test_deflation(self):
        self.assertAlmostEqual(
            inflation_adjusted_value(10000, -5, 1),
            10526.32,
            places=2
        )

    def test_future_present_value_consistency(self):
        for frequency in (1, 4, 12, 365):
            fv = future_value(10000, 8, 5, frequency)
            pv = present_value(fv, 8, 5, frequency)
            self.assertAlmostEqual(pv, 10000, places=6)

    def test_future_value_overflow(self):
        with self.assertRaises(ValueError):
            future_value(10000, 100, 10000)

    def test_simple_interest_overflow(self):
        with self.assertRaises(ValueError):
            simple_interest(1e308, 100, 100)

    def test_recurring_contribution_overflow(self):
        with self.assertRaises(ValueError):
            recurring_contribution(1000, 100, 10000)

    def test_present_value_underflow(self):
        with self.assertRaises(ValueError):
            present_value(10000, -99, 10000)

    def test_extremely_large_integer(self):
        with self.assertRaises(ValueError):
            future_value(10**1000, 8, 5)

    def test_validation_integer_overflow(self):
        with self.assertRaises(ValueError):
            validate_inputs(10**1000, 8, 5)

    def test_growth_duration_limit(self):
        with self.assertRaises(ValueError):
            investment_growth(10000, 8, 1001)

    def test_growth_duration_boundary(self):
        growth = investment_growth(10000, 0, 1000)
        self.assertEqual(len(growth), 1001)

    def test_small_rate_future_value(self):
        result = future_value(1e12, 1e-12, 100)
        self.assertAlmostEqual(
            result, 1000000000001.0, places=3
        )

    def test_small_rate_present_value(self):
        result = present_value(1e12, 1e-12, 100)
        self.assertAlmostEqual(
            result, 999999999999.0, places=3
        )


if __name__ == "__main__":
    unittest.main()