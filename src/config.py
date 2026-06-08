"""
Configuration and settings for the Financial Analysis Tool.
"""

import os
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_DIR = PROJECT_ROOT / "sample_data"
REPORTS_DIR = PROJECT_ROOT / "reports"
OUTPUT_DIR = PROJECT_ROOT / "output"

# Create directories if they don't exist
for directory in [DATA_DIR, REPORTS_DIR, OUTPUT_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

# Industry benchmarks (default values - can be customized)
INDUSTRY_BENCHMARKS = {
    "manufacturing": {
        "current_ratio": 1.5,
        "quick_ratio": 1.2,
        "gross_profit_margin": 0.35,
        "operating_margin": 0.15,
        "net_profit_margin": 0.08,
        "roa": 0.08,
        "roe": 0.15,
        "asset_turnover": 1.8,
        "debt_to_equity": 0.8,
        "interest_coverage": 4.5
    },
    "retail": {
        "current_ratio": 1.3,
        "quick_ratio": 0.9,
        "gross_profit_margin": 0.25,
        "operating_margin": 0.08,
        "net_profit_margin": 0.04,
        "roa": 0.06,
        "roe": 0.12,
        "asset_turnover": 2.5,
        "debt_to_equity": 1.2,
        "interest_coverage": 3.0
    },
    "technology": {
        "current_ratio": 2.0,
        "quick_ratio": 1.8,
        "gross_profit_margin": 0.60,
        "operating_margin": 0.25,
        "net_profit_margin": 0.18,
        "roa": 0.12,
        "roe": 0.20,
        "asset_turnover": 1.2,
        "debt_to_equity": 0.4,
        "interest_coverage": 8.0
    },
    "healthcare": {
        "current_ratio": 1.4,
        "quick_ratio": 1.1,
        "gross_profit_margin": 0.45,
        "operating_margin": 0.12,
        "net_profit_margin": 0.07,
        "roa": 0.08,
        "roe": 0.14,
        "asset_turnover": 1.5,
        "debt_to_equity": 0.7,
        "interest_coverage": 5.0
    },
    "finance": {
        "current_ratio": 1.2,
        "quick_ratio": 1.0,
        "gross_profit_margin": 0.50,
        "operating_margin": 0.20,
        "net_profit_margin": 0.15,
        "roa": 0.10,
        "roe": 0.18,
        "asset_turnover": 0.8,
        "debt_to_equity": 5.0,
        "interest_coverage": 3.0
    }
}

# Report configuration
REPORT_FORMAT = "xlsx"  # Options: xlsx, pdf, json
DATE_FORMAT = "%Y-%m-%d"
CURRENCY = "USD"

# Thresholds for SWOT analysis
SWOT_THRESHOLD_PERCENT = 10  # % difference from industry benchmark
