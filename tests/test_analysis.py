"""
Unit tests for Financial Analysis modules.
"""

import pytest
import pandas as pd
from datetime import datetime, timedelta
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from modules.data_ingestion import DataIngestion
from modules.financial_statements import FinancialStatements
from modules.ratio_analysis import RatioAnalysis


@pytest.fixture
def sample_transactions():
    """Create sample transaction data."""
    data = {
        'date': [datetime(2023, 1, 1), datetime(2023, 1, 2), datetime(2023, 1, 3)],
        'account_code': ['1000', '2000', '3000'],
        'account_name': ['Sales', 'COGS', 'Expenses'],
        'debit': [10000, 0, 0],
        'credit': [0, 5000, 2000],
        'description': ['Sale', 'Cost', 'Expense'],
        'category': ['Revenue', 'Cost of Goods Sold', 'Operating Expenses']
    }
    return pd.DataFrame(data)


class TestDataIngestion:
    """Test data ingestion module."""
    
    def test_validate_data(self, sample_transactions):
        """Test data validation."""
        ingestion = DataIngestion()
        assert ingestion._validate_data(sample_transactions) == True
    
    def test_clean_data(self, sample_transactions):
        """Test data cleaning."""
        ingestion = DataIngestion()
        ingestion.data = sample_transactions
        cleaned = ingestion.clean_data()
        assert len(cleaned) > 0
        assert 'date' in cleaned.columns


class TestFinancialStatements:
    """Test financial statements generation."""
    
    def test_income_statement(self, sample_transactions):
        """Test income statement generation."""
        fs = FinancialStatements(sample_transactions, "Test Company")
        income_stmt = fs.generate_income_statement()
        assert len(income_stmt) > 0
        assert 'Revenue' in income_stmt['Line Item'].values
    
    def test_balance_sheet(self, sample_transactions):
        """Test balance sheet generation."""
        fs = FinancialStatements(sample_transactions, "Test Company")
        balance_sheet = fs.generate_balance_sheet()
        assert len(balance_sheet) > 0
        assert 'TOTAL ASSETS' in balance_sheet['Line Item'].values


class TestRatioAnalysis:
    """Test ratio analysis module."""
    
    def test_ratio_calculation(self, sample_transactions):
        """Test ratio calculations."""
        fs = FinancialStatements(sample_transactions, "Test Company")
        income_stmt = fs.generate_income_statement()
        balance_sheet = fs.generate_balance_sheet()
        
        ra = RatioAnalysis(income_stmt, balance_sheet)
        ratios = ra.calculate_all_ratios()
        
        assert 'liquidity' in ratios
        assert 'profitability' in ratios
        assert 'efficiency' in ratios
        assert 'leverage' in ratios


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
