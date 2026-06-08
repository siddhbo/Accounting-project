"""
Utilities Module - Helper functions for reporting, formatting, and data generation.
"""

import pandas as pd
from pathlib import Path
from datetime import datetime, timedelta
import random
from typing import Dict, Optional


class ReportGenerator:
    """Generate reports in various formats."""
    
    def __init__(self, company_name: str, industry: str, statements: Dict,
                 ratios: Dict, swot_analyzer, benchmark: Dict):
        """Initialize report generator."""
        self.company_name = company_name
        self.industry = industry
        self.statements = statements
        self.ratios = ratios
        self.swot_analyzer = swot_analyzer
        self.benchmark = benchmark
        self.output_dir = Path(__file__).parent.parent / "reports"
        self.output_dir.mkdir(exist_ok=True)
    
    def export_to_excel(self) -> str:
        """Export all analysis to Excel file."""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = self.output_dir / f"{self.company_name}_{timestamp}_analysis.xlsx"
        
        with pd.ExcelWriter(output_file, engine='openpyxl') as writer:
            # Write financial statements
            self.statements["income_statement"].to_excel(
                writer, sheet_name="Income Statement", index=False
            )
            self.statements["balance_sheet"].to_excel(
                writer, sheet_name="Balance Sheet", index=False
            )
            self.statements["cash_flow_statement"].to_excel(
                writer, sheet_name="Cash Flow", index=False
            )
            
            # Write ratio analysis
            ra = self._get_ratio_analysis()
            if ra:
                ra.get_ratio_summary().to_excel(
                    writer, sheet_name="Ratio Summary", index=False
                )
                ra.compare_with_benchmark(self.benchmark).to_excel(
                    writer, sheet_name="Ratio Comparison", index=False
                )
            
            # Write SWOT analysis
            if self.swot_analyzer:
                company_swot = self.swot_analyzer.generate_company_swot()
                swot_df = self.swot_analyzer.get_swot_report()
                swot_df.to_excel(writer, sheet_name="SWOT Analysis", index=False)
        
        return str(output_file)
    
    def _get_ratio_analysis(self):
        """Get ratio analysis object for reporting."""
        from src.modules.ratio_analysis import RatioAnalysis
        return RatioAnalysis(
            self.statements["income_statement"],
            self.statements["balance_sheet"]
        )


def generate_sample_data(industry: str, days: int = 365) -> pd.DataFrame:
    """Generate sample transaction data for testing."""
    
    # Define sample accounts by industry
    accounts_by_industry = {
        "manufacturing": {
            "Revenue": [("1000", "Product Sales"), ("1001", "Service Revenue")],
            "Cost of Goods Sold": [("2000", "Raw Materials"), ("2001", "Labor")],
            "Operating Expenses": [("3000", "Salaries"), ("3001", "Rent"), ("3002", "Utilities")],
            "Current Assets": [("1100", "Cash"), ("1101", "Accounts Receivable")],
            "Non-Current Assets": [("1200", "Equipment"), ("1201", "Property")],
            "Current Liabilities": [("2100", "Accounts Payable"), ("2101", "Short-term Debt")],
            "Non-Current Liabilities": [("2200", "Long-term Debt")],
            "Equity": [("3100", "Common Stock"), ("3101", "Retained Earnings")],
            "Interest Expense": [("4000", "Interest Paid")],
            "Taxes": [("5000", "Income Tax")]
        },
        "retail": {
            "Revenue": [("1000", "Sales Revenue"), ("1001", "Other Revenue")],
            "Cost of Goods Sold": [("2000", "Inventory Cost"), ("2001", "Freight")],
            "Operating Expenses": [("3000", "Employee Wages"), ("3001", "Store Rent"), ("3002", "Utilities")],
            "Current Assets": [("1100", "Cash"), ("1101", "Inventory")],
            "Non-Current Assets": [("1200", "Store Fixtures"), ("1201", "Real Estate")],
            "Current Liabilities": [("2100", "Supplier Payables"), ("2101", "Current Debt")],
            "Non-Current Liabilities": [("2200", "Mortgage"), ("2201", "Equipment Financing")],
            "Equity": [("3100", "Owner's Capital"), ("3101", "Earnings")],
            "Interest Expense": [("4000", "Interest on Debt")],
            "Taxes": [("5000", "Income Taxes")]
        },
        "technology": {
            "Revenue": [("1000", "Software Sales"), ("1001", "Consulting Services"), ("1002", "Support")],
            "Cost of Goods Sold": [("2000", "Cloud Infrastructure"), ("2001", "Developer Costs")],
            "Operating Expenses": [("3000", "R&D"), ("3001", "Sales & Marketing"), ("3002", "Admin")],
            "Current Assets": [("1100", "Cash"), ("1101", "Receivables")],
            "Non-Current Assets": [("1200", "IP & Patents"), ("1201", "Office Equipment")],
            "Current Liabilities": [("2100", "Payables"), ("2101", "Accrued Expenses")],
            "Non-Current Liabilities": [("2200", "Deferred Revenue"), ("2201", "Loans")],
            "Equity": [("3100", "Common Stock"), ("3101", "Retained Earnings")],
            "Interest Expense": [("4000", "Interest Expense")],
            "Taxes": [("5000", "Tax Expense")]
        }
    }
    
    accounts = accounts_by_industry.get(industry, accounts_by_industry["manufacturing"])
    
    transactions = []
    start_date = datetime.now() - timedelta(days=days)
    
    for day in range(days):
        current_date = start_date + timedelta(days=day)
        
        # Generate random transactions
        for category, account_list in accounts.items():
            if random.random() > 0.6:  # 40% chance of transaction
                account_code, account_name = random.choice(account_list)
                
                # Determine debit/credit based on category
                amount = random.uniform(100, 10000)
                if category in ["Revenue", "Current Liabilities", "Non-Current Liabilities", "Equity", "Interest Expense", "Taxes"]:
                    debit = 0
                    credit = amount
                else:
                    debit = amount
                    credit = 0
                
                transactions.append({
                    'date': current_date,
                    'account_code': account_code,
                    'account_name': account_name,
                    'debit': debit,
                    'credit': credit,
                    'description': f"{category} transaction",
                    'category': category
                })
    
    return pd.DataFrame(transactions)


def format_currency(value: float, currency: str = "USD") -> str:
    """Format value as currency."""
    symbols = {"USD": "$", "EUR": "€", "GBP": "£"}
    symbol = symbols.get(currency, currency)
    return f"{symbol}{value:,.2f}"


def format_percentage(value: float, decimals: int = 2) -> str:
    """Format value as percentage."""
    return f"{value:.{decimals}f}%"


def get_color_status(value: float, benchmark: float, threshold: float = 10) -> str:
    """Get status indicator based on variance from benchmark."""
    if benchmark == 0:
        return "⊘"
    
    variance = ((value - benchmark) / benchmark * 100)
    
    if variance > threshold:
        return "✓"  # Above threshold - good
    elif variance < -threshold:
        return "✗"  # Below threshold - bad
    else:
        return "•"  # Within threshold - neutral


def print_formatted_table(data: list, headers: list, col_widths: list = None):
    """Print a formatted table to console."""
    if col_widths is None:
        col_widths = [max(len(str(h)), max(len(str(row[i])) for row in data)) for i, h in enumerate(headers)]
    
    # Print header
    header_row = " | ".join(f"{h:<{w}}" for h, w in zip(headers, col_widths))
    print(header_row)
    print("-" * len(header_row))
    
    # Print rows
    for row in data:
        print(" | ".join(f"{str(v):<{w}}" for v, w in zip(row, col_widths)))
