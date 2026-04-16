"""
metrics.py
----------
Pure functions for hedge fund performance calculations.
All inputs are monthly return percentages (e.g. 1.2 means +1.2%).
"""

import math
from typing import Any

MONTHS_PER_YEAR = 12
RISK_FREE_ANNUAL = 0.05  # 5% annual risk-free rate assumption


def annualized_return(monthly_returns: list[float]) -> float:
    """Compound monthly returns into an annualized figure.

    Args:
        monthly_returns: List of monthly returns in percent.

    Returns:
        Annualized return as a percentage.
    """
    if not monthly_returns:
        return 0.0

    cumulative = 1.0
    for r in monthly_returns:
        cumulative *= 1 + r / 100

    n_months = len(monthly_returns)
    ann = (cumulative ** (MONTHS_PER_YEAR / n_months) - 1) * 100
    return ann


def annualized_volatility(monthly_returns: list[float]) -> float:
    """Calculate annualized volatility from monthly returns.

    Args:
        monthly_returns: List of monthly returns in percent.

    Returns:
        Annualized volatility as a percentage.
    """
    if len(monthly_returns) < 2:
        return 0.0

    mean = sum(monthly_returns) / len(monthly_returns)
    variance = sum((r - mean) ** 2 for r in monthly_returns) / (
        len(monthly_returns) - 1
    )
    monthly_vol = math.sqrt(variance)
    return monthly_vol * math.sqrt(MONTHS_PER_YEAR)


def sharpe_ratio(monthly_returns: list[float]) -> float:
    """Calculate annualized Sharpe ratio.

    Uses RISK_FREE_ANNUAL as the risk-free rate assumption.

    Args:
        monthly_returns: List of monthly returns in percent.

    Returns:
        Sharpe ratio (annualized). Returns 0.0 if volatility is zero.
    """
    ann_ret = annualized_return(monthly_returns)
    ann_vol = annualized_volatility(monthly_returns)

    if ann_vol == 0:
        return 0.0

    return (ann_ret - RISK_FREE_ANNUAL) / ann_vol


def max_drawdown(monthly_returns: list[float]) -> float:
    """Calculate maximum drawdown from peak.

    Args:
        monthly_returns: List of monthly returns in percent.

    Returns:
        Max drawdown as a negative percentage (e.g. -5.2 means -5.2%).
    """
    if not monthly_returns:
        return 0.0

    cumulative = 1.0
    peak = 1.0
    worst_dd = 0.0

    for r in monthly_returns:
        cumulative *= 1 + r / 100
        if cumulative > peak:
            peak = cumulative
        dd = (cumulative - peak) / peak * 100
        if dd < worst_dd:
            worst_dd = dd

    return worst_dd


def compute_fund_metrics(fund: dict[str, Any]) -> dict[str, Any]:
    """Compute all performance metrics for a single fund.

    Args:
        fund: A fund dictionary with at least a monthly_returns field.

    Returns:
        A new dictionary combining fund info with computed metrics.
    """
    returns = fund["monthly_returns"]

    return {
        "name": fund["name"],
        "manager": fund["manager"],
        "strategy": fund["strategy"],
        "status": fund["status"],
        "ann_return": round(annualized_return(returns), 2),
        "ann_vol": round(annualized_volatility(returns), 2),
        "sharpe": round(sharpe_ratio(returns), 2),
        "max_dd": round(max_drawdown(returns), 2),
        "n_months": len(returns),
    }
