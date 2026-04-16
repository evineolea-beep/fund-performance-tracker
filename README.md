# Fund Performance Tracker

A lightweight Python CLI tool for analyzing hedge fund returns. Reads fund data from a JSON file, calculates key performance metrics (Sharpe ratio, max drawdown, annualized return, volatility), and prints a formatted summary table to your terminal.

## Features

- **Performance metrics** — Sharpe ratio, max drawdown, annualized return, annualized volatility
- **Sortable output** — sort by any metric from the command line
- **Search / filter** — filter funds by name or strategy
- **Color coded** — positive returns in green, negative in red, status badges
- **Export to CSV** — optional `--export` flag writes results to a CSV file
- **Zero external dependencies** — uses only the Python standard library

## Project Structure

```
fund-performance-tracker/
├── src/
│   └── tracker/
│       ├── __init__.py
│       ├── cli.py           # Argument parsing and entry point
│       ├── metrics.py       # Performance calculations
│       ├── display.py       # Terminal table formatting
│       └── loader.py        # JSON data loader
├── data/
│   └── funds.json           # Sample fund dataset
├── tests/
│   ├── __init__.py
│   └── test_metrics.py      # Unit tests for metrics module
├── pyproject.toml
├── .gitignore
├── LICENSE
└── README.md
```

## Getting Started

### Requirements

- Python 3.9+

### Installation

```bash
git clone https://github.com/evineolea-beep/fund-performance-tracker.git
cd fund-performance-tracker
```

No dependencies to install. Run directly:

```bash
python -m src.tracker.cli
```

### Usage Examples

```bash
# Default: show all funds sorted by Sharpe ratio
python -m src.tracker.cli

# Sort by max drawdown
python -m src.tracker.cli --sort drawdown

# Filter by strategy
python -m src.tracker.cli --strategy "Global Macro"

# Search by fund name
python -m src.tracker.cli --search "Meridian"

# Export to CSV
python -m src.tracker.cli --export results.csv

# Combine flags
python -m src.tracker.cli --strategy "Equity" --sort return --export equity_funds.csv
```

### Available Sort Keys

| Key | Metric |
|-----|--------|
| `sharpe` | Sharpe Ratio (default) |
| `return` | Annualized Return |
| `vol` | Annualized Volatility |
| `drawdown` | Max Drawdown |
| `name` | Fund Name |

## Data Format

Fund data lives in `data/funds.json`. Each entry follows this schema:

```json
{
  "name": "Meridian Global Macro Fund",
  "manager": "Alexandra Reeves",
  "strategy": "Global Macro",
  "status": "Active",
  "monthly_returns": [0.8, 1.2, -0.3, 0.9, ...]
}
```

The `monthly_returns` array contains monthly return percentages. All performance metrics are derived from this series.

## Running Tests

```bash
python -m pytest tests/ -v
```

Or without pytest:

```bash
python -m unittest discover tests -v
```

## License

MIT — see [LICENSE](LICENSE).
