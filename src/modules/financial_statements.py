"""
Financial Statements Module - Generates P&L, Balance Sheet, and Cash Flow statements.
"""

import pandas as pd
from datetime import datetime


class FinancialStatements:
    """Generate financial statements from transaction data."""
    
    def __init__(self, transactions_df: pd.DataFrame, company_name: str = "Company"):
        """
        Initialize financial statements generator.
        
        Args:
            transactions_df: DataFrame with columns: date, account_code, account_name, 
                           debit, credit, description, category
            company_name: Name of the company
        """
        self.transactions = transactions_df.copy()
        self.company_name = company_name
        self.period_start = transactions_df['date'].min()
        self.period_end = transactions_df['date'].max()
    
    def generate_income_statement(self) -> pd.DataFrame:
        """Generate Income Statement (P&L) for the period."""
        
        # Categorize accounts and calculate totals
        revenue = self._sum_category("Revenue")
        cogs = self._sum_category("Cost of Goods Sold")
        gross_profit = revenue - cogs
        
        operating_expenses = self._sum_category("Operating Expenses")
        ebit = gross_profit - operating_expenses
        
        interest_expense = self._sum_category("Interest Expense")
        ebt = ebit - interest_expense
        
        taxes = self._sum_category("Taxes")
        net_income = ebt - taxes
        
        statement = {
            "Period": f"{self.period_start.date()} to {self.period_end.date()}",
            "": "",
            "Revenue": revenue,
            "Cost of Goods Sold": -cogs,
            "Gross Profit": gross_profit,
            "": "",
            "Operating Expenses": -operating_expenses,
            "EBIT (Operating Income)": ebit,
            "": "",
            "Interest Expense": -interest_expense,
            "EBT (Earnings Before Tax)": ebt,
            "": "",
            "Taxes": -taxes,
            "NET INCOME": net_income
        }
        
        df = pd.DataFrame({
            "Line Item": statement.keys(),
            "Amount": statement.values()
        })
        
        return df
    
    def generate_balance_sheet(self) -> pd.DataFrame:
        """Generate Balance Sheet as of period end."""
        
        # Assets
        current_assets = self._sum_category("Current Assets")
        non_current_assets = self._sum_category("Non-Current Assets")
        total_assets = current_assets + non_current_assets
        
        # Liabilities
        current_liabilities = self._sum_category("Current Liabilities")
        non_current_liabilities = self._sum_category("Non-Current Liabilities")
        total_liabilities = current_liabilities + non_current_liabilities
        
        # Equity
        equity = self._sum_category("Equity")
        total_liabilities_equity = total_liabilities + equity
        
        statement = {
            "ASSETS": "",
            "Current Assets": current_assets,
            "Non-Current Assets": non_current_assets,
            "TOTAL ASSETS": total_assets,
            "": "",
            "LIABILITIES": "",
            "Current Liabilities": current_liabilities,
            "Non-Current Liabilities": non_current_liabilities,
            "TOTAL LIABILITIES": total_liabilities,
            "": "",
            "EQUITY": "",
            "Shareholders' Equity": equity,
            "TOTAL LIABILITIES & EQUITY": total_liabilities_equity,
        }
        
        df = pd.DataFrame({
            "Line Item": statement.keys(),
            "Amount": statement.values()
        })
        
        return df
    
    def generate_cash_flow_statement(self) -> pd.DataFrame:
        """Generate Cash Flow Statement for the period."""
        
        # Operating Activities
        net_income = self._calculate_net_income()
        operating_cf = self._sum_category("Operating Cash Flow") + net_income
        
        # Investing Activities
        investing_cf = self._sum_category("Investing Cash Flow")
        
        # Financing Activities
        financing_cf = self._sum_category("Financing Cash Flow")
        
        net_change = operating_cf + investing_cf + financing_cf
        beginning_cash = self._sum_category("Cash") * 0.5  # Assume conservative starting balance
        ending_cash = beginning_cash + net_change
        
        statement = {
            "OPERATING ACTIVITIES": "",
            "Operating Cash Flow": operating_cf,
            "": "",
            "INVESTING ACTIVITIES": "",
            "Investing Cash Flow": investing_cf,
            "": "",
            "FINANCING ACTIVITIES": "",
            "Financing Cash Flow": financing_cf,
            "": "",
            "Net Change in Cash": net_change,
            "Beginning Cash Balance": beginning_cash,
            "Ending Cash Balance": ending_cash
        }
        
        df = pd.DataFrame({
            "Line Item": statement.keys(),
            "Amount": statement.values()
        })
        
        return df
    
    def _sum_category(self, category: str) -> float:
        """Sum all transactions in a specific category."""
        mask = self.transactions['category'].str.lower() == category.lower()
        debits = self.transactions[mask]['debit'].sum()
        credits = self.transactions[mask]['credit'].sum()
        return debits - credits
    
    def _calculate_net_income(self) -> float:
        """Calculate net income from revenue minus expenses."""
        revenue = self._sum_category("Revenue")
        expenses = (
            self._sum_category("Cost of Goods Sold") +
            self._sum_category("Operating Expenses") +
            self._sum_category("Interest Expense") +
            self._sum_category("Taxes")
        )
        return revenue - expenses
    
    def get_all_statements(self) -> dict:
        """Return all three financial statements."""
        return {
            "income_statement": self.generate_income_statement(),
            "balance_sheet": self.generate_balance_sheet(),
            "cash_flow_statement": self.generate_cash_flow_statement()
        }
