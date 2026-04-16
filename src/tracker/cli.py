"""
cli.py
------
Command line interface for the Fund Performance Tracker.

Usage:
    python -m src.tracker.cli [OPTIONS]

Options:
    --data PATH         Path to fund JSON file (default: data/funds.json)
    --sort KEY          Sort by: sharpe, return, vol, drawdown, name (default: sharpe)
    --strategy TEXT     Filter by strategy (case insensitive, partial match)
    --search TEXT       Search fund names (case insensitive, partial match)
    --export PATH       Export results to CSV
    --help              Show this help message
"""

import argparse
import sys
from typing import Any

from src.tracker.loader import load_funds
from src.tracker.metrics import compute_fund_metrics
from src.tracker.display import print_table, export_csv

SORT_KEYS = {
    "sharpe":   ("sharpe",     True),
    "return":   ("ann_return", True),
    "vol":      ("ann_vol",    False),
    "drawdown": ("max_dd",     False),
    "name":     ("name",       False),
}


def parse_args() -> argparse.Namespace:
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Fund Performance Tracker — hedge fund analytics CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--data",
        default="data/funds.json",
        help="Path to fund JSON file (default: data/funds.json)",
    )
    parser.add_argument(
        "--sort",
        default="sharpe",
        choices=SORT_KEYS.keys(),
        help="Sort key (default: sharpe)",
    )
    parser.add_argument(
        "--strategy",
        default=None,
        help="Filter by strategy (case insensitive, partial match)",
    )
    parser.add_argument(
        "--search",
        default=None,
        help="Search fund names (case insensitive, partial match)",
    )
    parser.add_argument(
        "--export",
        default=None,
        metavar="PATH",
        help="Export results to CSV file",
    )
    return parser.parse_args()


def filter_funds(
    funds: list[dict[str, Any]],
    strategy: str | None = None,
    search: str | None = None,
) -> list[dict[str, Any]]:
    """Apply strategy and name filters.

    Args:
        funds: List of fund metric dictionaries.
        strategy: Optional strategy filter string.
        search: Optional fund name search string.

    Returns:
        Filtered list of funds.
    """
    result = funds

    if strategy:
        q = strategy.lower()
        result = [f for f in result if q in f["strategy"].lower()]

    if search:
        q = search.lower()
        result = [f for f in result if q in f["name"].lower()]

    return result


def sort_funds(
    funds: list[dict[str, Any]], sort_key: str
) -> list[dict[str, Any]]:
    """Sort funds by the given key.

    Args:
        funds: List of fund metric dictionaries.
        sort_key: One of the SORT_KEYS.

    Returns:
        Sorted list of funds.
    """
    field, descending = SORT_KEYS[sort_key]
    return sorted(funds, key=lambda f: f[field], reverse=descending)


def main() -> None:
    """Entry point for the CLI."""
    args = parse_args()

    try:
        raw_funds = load_funds(args.data)
    except (FileNotFoundError, ValueError) as e:
        print(f"\033[31mError: {e}\033[0m", file=sys.stderr)
        sys.exit(1)

    metrics = [compute_fund_metrics(fund) for fund in raw_funds]
    filtered = filter_funds(metrics, strategy=args.strategy, search=args.search)
    sorted_funds = sort_funds(filtered, args.sort)

    print_table(sorted_funds, sort_key=args.sort)

    if args.export:
        export_csv(sorted_funds, args.export)


if __name__ == "__main__":
    main()
