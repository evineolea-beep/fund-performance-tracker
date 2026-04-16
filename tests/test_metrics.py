"""
test_metrics.py
---------------
Unit tests for the metrics module.
"""

import unittest
from src.tracker.metrics import (
    annualized_return,
    annualized_volatility,
    sharpe_ratio,
    max_drawdown,
    compute_fund_metrics,
)


class TestAnnualizedReturn(unittest.TestCase):
    """Tests for annualized_return()."""

    def test_empty_returns(self):
        self.assertEqual(annualized_return([]), 0.0)

    def test_positive_returns(self):
        result = annualized_return([1.0] * 12)
        self.assertGreater(result, 12.0)

    def test_flat_returns(self):
        result = annualized_return([0.0] * 12)
        self.assertAlmostEqual(result, 0.0, places=4)

    def test_negative_returns(self):
        result = annualized_return([-1.0] * 12)
        self.assertLess(result, 0.0)


class TestAnnualizedVolatility(unittest.TestCase):
    """Tests for annualized_volatility()."""

    def test_empty_returns(self):
        self.assertEqual(annualized_volatility([]), 0.0)

    def test_single_return(self):
        self.assertEqual(annualized_volatility([1.0]), 0.0)

    def test_constant_returns(self):
        result = annualized_volatility([1.0, 1.0, 1.0, 1.0])
        self.assertAlmostEqual(result, 0.0, places=6)

    def test_varying_returns(self):
        result = annualized_volatility([2.0, -1.0, 3.0, -2.0])
        self.assertGreater(result, 0.0)


class TestSharpeRatio(unittest.TestCase):
    """Tests for sharpe_ratio()."""

    def test_zero_volatility(self):
        result = sharpe_ratio([1.0, 1.0, 1.0, 1.0])
        self.assertEqual(result, 0.0)

    def test_positive_sharpe(self):
        result = sharpe_ratio([2.0, 1.5, 2.5, 1.8, 2.0, 1.7] * 2)
        self.assertGreater(result, 0.0)


class TestMaxDrawdown(unittest.TestCase):
    """Tests for max_drawdown()."""

    def test_empty_returns(self):
        self.assertEqual(max_drawdown([]), 0.0)

    def test_no_drawdown(self):
        result = max_drawdown([1.0, 1.0, 1.0])
        self.assertAlmostEqual(result, 0.0, places=6)

    def test_known_drawdown(self):
        result = max_drawdown([10.0, -10.0])
        self.assertLess(result, 0.0)
        self.assertAlmostEqual(result, -10.0, places=0)


class TestComputeFundMetrics(unittest.TestCase):
    """Tests for compute_fund_metrics()."""

    def test_returns_all_fields(self):
        fund = {
            "name": "Test Fund",
            "manager": "Test PM",
            "strategy": "Global Macro",
            "status": "Active",
            "monthly_returns": [1.0, -0.5, 0.8, 0.3],
        }
        result = compute_fund_metrics(fund)
        expected_keys = {
            "name", "manager", "strategy", "status",
            "ann_return", "ann_vol", "sharpe", "max_dd", "n_months",
        }
        self.assertEqual(set(result.keys()), expected_keys)
        self.assertEqual(result["n_months"], 4)
        self.assertEqual(result["name"], "Test Fund")


if __name__ == "__main__":
    unittest.main()
