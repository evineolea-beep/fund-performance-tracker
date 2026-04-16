"""
loader.py
---------
Loads fund data from a JSON file and validates the schema.
"""

import json
from pathlib import Path
from typing import Any


def load_funds(filepath: str = "data/funds.json") -> list[dict[str, Any]]:
    """Load fund entries from a JSON file.

    Args:
        filepath: Path to the JSON data file.

    Returns:
        A list of fund dictionaries, each containing name, manager,
        strategy, status, and monthly_returns fields.

    Raises:
        FileNotFoundError: If the data file does not exist.
        ValueError: If any fund entry is missing required fields.
    """
    path = Path(filepath)
    if not path.exists():
        raise FileNotFoundError(f"Data file not found: {filepath}")

    with open(path, encoding="utf-8") as f:
        funds = json.load(f)

    required_fields = {"name", "manager", "strategy", "status", "monthly_returns"}

    for i, fund in enumerate(funds):
        missing = required_fields - set(fund.keys())
        if missing:
            raise ValueError(
                f"Fund at index {i} is missing required fields: {missing}"
            )
        if not isinstance(fund["monthly_returns"], list):
            raise ValueError(
                f"Fund \"{fund['name']}\" monthly_returns must be a list"
            )

    return funds
