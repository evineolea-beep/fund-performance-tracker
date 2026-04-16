"""
display.py
----------
Terminal table formatting with ANSI color support.
"""

import csv
from typing import Any

# ANSI color codes
GREEN = "\033[32m"
RED = "\033[31m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
BOLD = "\033[1m"
DIM = "\033[2m"
RESET = "\033[0m"


def colorize_value(value: float, suffix: str = "%") -> str:
    """Apply green/red coloring based on sign."""
    if value > 0:
        return f"{GREEN}+{value:.2f}{suffix}{RESET}"
    elif value < 0:
        return f"{RED}{value:.2f}{suffix}{RESET}"
    return f"{value:.2f}{suffix}"


def colorize_status(status: str) -> str:
    """Apply color to fund status."""
    colors = {
        "Active": GREEN,
        "Watch": YELLOW,
        "Redeeming": RED,
    }
    color = colors.get(status, "")
    return f"{color}{status}{RESET}"


def print_table(funds: list[dict[str, Any]], sort_key: str = "sharpe") -> None:
    """Print a formatted performance table to stdout.

    Args:
        funds: List of fund metric dictionaries from compute_fund_metrics.
        sort_key: Column to sort by.
    """
    if not funds:
        print(f"\n{DIM}No funds to display.{RESET}")
        return

    print()
    print(f"{BOLD}{CYAN}{'='*100}{RESET}")
    print(f"{BOLD}{CYAN}  FUND PERFORMANCE TRACKER{RESET}")
    print(f"{BOLD}{CYAN}{'='*100}{RESET}")
    print(f"  {DIM}Sorted by: {sort_key} | {len(funds)} fund(s) | Rf = 5.0% annual{RESET}")
    print(f"{CYAN}{'─'*100}{RESET}")

    headers = [
        ("Fund Name", 34),
        ("Strategy", 22),
        ("Ann.Ret", 10),
        ("Ann.Vol", 10),
        ("Sharpe", 8),
        ("Max DD", 10),
        ("Status", 12),
    ]

    header_str = "  "
    for name, width in headers:
        header_str += f"{BOLD}{name:<{width}}{RESET}"
    print(header_str)
    print(f"{CYAN}{'─'*100}{RESET}")

    for fund in funds:
        name = fund["name"][:32]
        strategy = fund["strategy"][:20]
        ann_ret = colorize_value(fund["ann_return"])
        ann_vol = f"{fund['ann_vol']:.2f}%"
        sharpe_val = fund["sharpe"]
        sharpe_color = GREEN if sharpe_val >= 1.0 else (YELLOW if sharpe_val >= 0.5 else RED)
        sharpe_str = f"{sharpe_color}{sharpe_val:.2f}{RESET}"
        max_dd = colorize_value(fund["max_dd"])
        status = colorize_status(fund["status"])

        print(
            f"  {name:<34}{strategy:<22}"
            f"{ann_ret:<22}{ann_vol:<10}"
            f"{sharpe_str:<20}{max_dd:<22}{status}"
        )

    print(f"{CYAN}{'─'*100}{RESET}")
    print()


def export_csv(funds: list[dict[str, Any]], filepath: str) -> None:
    """Export fund metrics to a CSV file.

    Args:
        funds: List of fund metric dictionaries.
        filepath: Output CSV file path.
    """
    if not funds:
        print(f"{YELLOW}No data to export.{RESET}")
        return

    fieldnames = [
        "name", "manager", "strategy", "status",
        "ann_return", "ann_vol", "sharpe", "max_dd", "n_months",
    ]

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(funds)

    print(f"{GREEN}Exported {len(funds)} funds to {filepath}{RESET}")
