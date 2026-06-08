"""
Ratio Analysis Module - Calculates key financial ratios and KPIs.
"""

import pandas as pd
from typing import Dict


class RatioAnalysis:
    """Calculate financial ratios from statements."""
    
    def __init__(self, income_statement: pd.DataFrame, balance_sheet: pd.DataFrame):
        """
        Initialize ratio analysis.
        
        Args:
            income_statement: Income statement DataFrame
            balance_sheet: Balance sheet DataFrame
        """
        self.income_statement = income_statement
        self.balance_sheet = balance_sheet
        self.ratios = {}
    
    def _get_value(self, statement: pd.DataFrame, line_item: str) -> float:
        """Extract value from a financial statement."""
        try:
            return float(statement[statement['Line Item'] == line_item]['Amount'].values[0])
        except (IndexError, ValueError):
            return 0
    
    def calculate_liquidity_ratios(self) -> Dict[str, float]:
        """Calculate liquidity ratios."""
        current_assets = self._get_value(self.balance_sheet, "Current Assets")
        current_liabilities = self._get_value(self.balance_sheet, "Current Liabilities")
        
        ratios = {
            "current_ratio": current_assets / current_liabilities if current_liabilities != 0 else 0,
            "quick_ratio": (current_assets * 0.75) / current_liabilities if current_liabilities != 0 else 0,
            "cash_ratio": (current_assets * 0.3) / current_liabilities if current_liabilities != 0 else 0
        }
        
        return ratios
    
    def calculate_profitability_ratios(self) -> Dict[str, float]:
        """Calculate profitability ratios."""
        revenue = self._get_value(self.income_statement, "Revenue")
        gross_profit = self._get_value(self.income_statement, "Gross Profit")
        ebit = self._get_value(self.income_statement, "EBIT (Operating Income)")
        net_income = self._get_value(self.income_statement, "NET INCOME")
        
        total_assets = self._get_value(self.balance_sheet, "TOTAL ASSETS")
        equity = self._get_value(self.balance_sheet, "Shareholders' Equity")
        
        ratios = {
            "gross_profit_margin": (gross_profit / revenue * 100) if revenue != 0 else 0,
            "operating_margin": (ebit / revenue * 100) if revenue != 0 else 0,
            "net_profit_margin": (net_income / revenue * 100) if revenue != 0 else 0,
            "roa": (net_income / total_assets * 100) if total_assets != 0 else 0,
            "roe": (net_income / equity * 100) if equity != 0 else 0
        }
        
        return ratios
    
    def calculate_efficiency_ratios(self) -> Dict[str, float]:
        """Calculate efficiency ratios."""
        revenue = self._get_value(self.income_statement, "Revenue")
        cogs = abs(self._get_value(self.income_statement, "Cost of Goods Sold"))
        total_assets = self._get_value(self.balance_sheet, "TOTAL ASSETS")
        
        ratios = {
            "asset_turnover": revenue / total_assets if total_assets != 0 else 0,
            "receivables_turnover": revenue / (total_assets * 0.2) if total_assets != 0 else 0,
            "inventory_turnover": cogs / (total_assets * 0.15) if total_assets != 0 else 0
        }
        
        return ratios
    
    def calculate_leverage_ratios(self) -> Dict[str, float]:
        """Calculate leverage ratios."""
        total_debt = self._get_value(self.balance_sheet, "TOTAL LIABILITIES")
        total_assets = self._get_value(self.balance_sheet, "TOTAL ASSETS")
        equity = self._get_value(self.balance_sheet, "Shareholders' Equity")
        ebit = self._get_value(self.income_statement, "EBIT (Operating Income)")
        interest_expense = abs(self._get_value(self.income_statement, "Interest Expense"))
        
        ratios = {
            "debt_to_equity": total_debt / equity if equity != 0 else 0,
            "debt_to_assets": total_debt / total_assets if total_assets != 0 else 0,
            "interest_coverage": ebit / interest_expense if interest_expense != 0 else 0,
            "debt_ratio": total_debt / total_assets if total_assets != 0 else 0
        }
        
        return ratios
    
    def calculate_all_ratios(self) -> Dict[str, Dict[str, float]]:
        """Calculate all financial ratios."""
        self.ratios = {
            "liquidity": self.calculate_liquidity_ratios(),
            "profitability": self.calculate_profitability_ratios(),
            "efficiency": self.calculate_efficiency_ratios(),
            "leverage": self.calculate_leverage_ratios()
        }
        return self.ratios
    
    def get_ratio_summary(self) -> pd.DataFrame:
        """Get all ratios in a DataFrame format."""
        if not self.ratios:
            self.calculate_all_ratios()
        
        data = []
        for category, ratios in self.ratios.items():
            for ratio_name, value in ratios.items():
                data.append({
                    "Category": category.title(),
                    "Ratio": ratio_name.title(),
                    "Value": round(value, 2)
                })
        
        return pd.DataFrame(data)
    
    def compare_with_benchmark(self, benchmark: Dict[str, float]) -> pd.DataFrame:
        """Compare calculated ratios with industry benchmarks."""
        if not self.ratios:
            self.calculate_all_ratios()
        
        comparison = []
        for category, ratios in self.ratios.items():
            for ratio_name, value in ratios.items():
                bench_key = ratio_name
                benchmark_value = benchmark.get(bench_key, None)
                
                if benchmark_value:
                    variance = ((value - benchmark_value) / benchmark_value * 100) if benchmark_value != 0 else 0
                    status = "✓ Above" if value > benchmark_value else "✗ Below"
                else:
                    variance = 0
                    status = "N/A"
                
                comparison.append({
                    "Ratio": ratio_name.title(),
                    "Company": round(value, 3),
                    "Industry": round(benchmark_value, 3) if benchmark_value else "N/A",
                    "Variance %": round(variance, 2),
                    "Status": status
                })
        
        return pd.DataFrame(comparison)
