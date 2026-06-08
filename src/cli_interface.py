"""
CLI Interface Module - Interactive user input and workflow management.
"""

import sys
import os
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pandas as pd
from src.config import INDUSTRY_BENCHMARKS
from src.modules.data_ingestion import DataIngestion
from src.modules.financial_statements import FinancialStatements
from src.modules.ratio_analysis import RatioAnalysis
from src.modules.swot_analysis import SWOTAnalysis
from src.utils import ReportGenerator


class FinancialAnalysisCLI:
    """Interactive CLI for financial analysis workflow."""
    
    def __init__(self):
        self.company_name = None
        self.industry = None
        self.transactions = None
        self.statements = None
        self.ratios = None
        self.swot = None
        self.benchmark = None
    
    def run(self):
        """Run the main CLI workflow."""
        print("\n" + "="*60)
        print("  FINANCIAL ANALYSIS & SWOT TOOL")
        print("="*60)
        
        # Step 1: Collect user inputs
        self._collect_inputs()
        
        # Step 2: Load and validate data
        self._load_data()
        
        # Step 3: Generate financial statements
        self._generate_statements()
        
        # Step 4: Calculate ratios
        self._calculate_ratios()
        
        # Step 5: Generate SWOT analysis
        self._generate_swot()
        
        # Step 6: Display results
        self._display_results()
        
        # Step 7: Export reports
        self._export_reports()
        
        print("\n" + "="*60)
        print("  Analysis Complete!")
        print("="*60 + "\n")
    
    def _collect_inputs(self):
        """Collect user inputs for company and data source."""
        print("\n📋 STEP 1: User Information")
        print("-" * 60)
        
        self.company_name = input("Enter company name: ").strip()
        
        print("\nAvailable industries:")
        for i, industry in enumerate(INDUSTRY_BENCHMARKS.keys(), 1):
            print(f"  {i}. {industry.title()}")
        
        choice = input("\nSelect industry (number or name): ").strip()
        
        if choice.isdigit():
            industries = list(INDUSTRY_BENCHMARKS.keys())
            self.industry = industries[int(choice) - 1] if 0 < int(choice) <= len(industries) else "manufacturing"
        else:
            self.industry = choice.lower() if choice.lower() in INDUSTRY_BENCHMARKS else "manufacturing"
        
        self.benchmark = INDUSTRY_BENCHMARKS.get(self.industry, INDUSTRY_BENCHMARKS["manufacturing"])
        print(f"✓ Using {self.industry.title()} industry benchmarks")
    
    def _load_data(self):
        """Load transaction data from user-specified source."""
        print("\n📂 STEP 2: Data Ingestion")
        print("-" * 60)
        
        print("Data source options:")
        print("  1. CSV file")
        print("  2. Excel file")
        print("  3. SQLite database")
        print("  4. Generate sample data")
        
        choice = input("\nSelect data source (1-4): ").strip()
        
        ingestion = DataIngestion()
        
        try:
            if choice == "1":
                file_path = input("Enter CSV file path: ").strip()
                self.transactions = ingestion.load_csv(file_path)
            elif choice == "2":
                file_path = input("Enter Excel file path: ").strip()
                self.transactions = ingestion.load_excel(file_path)
            elif choice == "3":
                db_path = input("Enter database path: ").strip()
                query = input("Enter SQL query to retrieve transactions: ").strip()
                self.transactions = ingestion.load_database(db_path, query)
            else:
                # Generate sample data
                from src.utils import generate_sample_data
                self.transactions = generate_sample_data(self.industry)
                print("✓ Generated sample data")
            
            self.transactions = ingestion.clean_data()
            summary = ingestion.get_summary()
            print(f"\n📊 Data Summary:")
            for key, value in summary.items():
                print(f"  {key}: {value}")
        
        except Exception as e:
            print(f"✗ Error loading data: {e}")
            sys.exit(1)
    
    def _generate_statements(self):
        """Generate financial statements from transaction data."""
        print("\n📈 STEP 3: Financial Statements Generation")
        print("-" * 60)
        
        try:
            fs = FinancialStatements(self.transactions, self.company_name)
            self.statements = fs.get_all_statements()
            print("✓ Income Statement generated")
            print("✓ Balance Sheet generated")
            print("✓ Cash Flow Statement generated")
        except Exception as e:
            print(f"✗ Error generating statements: {e}")
            sys.exit(1)
    
    def _calculate_ratios(self):
        """Calculate financial ratios and compare with benchmarks."""
        print("\n💹 STEP 4: Ratio Analysis")
        print("-" * 60)
        
        try:
            ra = RatioAnalysis(
                self.statements["income_statement"],
                self.statements["balance_sheet"]
            )
            self.ratios = ra.calculate_all_ratios()
            
            print("✓ Liquidity ratios calculated")
            print("✓ Profitability ratios calculated")
            print("✓ Efficiency ratios calculated")
            print("✓ Leverage ratios calculated")
            
            # Show comparison
            comparison = ra.compare_with_benchmark(self.benchmark)
            print("\n📊 Ratio Comparison vs Industry Benchmark:")
            print(comparison.to_string(index=False))
        
        except Exception as e:
            print(f"✗ Error calculating ratios: {e}")
            sys.exit(1)
    
    def _generate_swot(self):
        """Generate SWOT analysis."""
        print("\n🎯 STEP 5: SWOT Analysis")
        print("-" * 60)
        
        try:
            swot_analyzer = SWOTAnalysis(
                self.company_name,
                self.industry,
                self.ratios,
                self.benchmark
            )
            
            # Industry SWOT
            industry_swot = swot_analyzer.generate_industry_swot()
            print(f"\n{self.industry.upper()} INDUSTRY SWOT:")
            print(f"  Strengths: {len(industry_swot['strengths'])} identified")
            print(f"  Weaknesses: {len(industry_swot['weaknesses'])} identified")
            print(f"  Opportunities: {len(industry_swot['opportunities'])} identified")
            print(f"  Threats: {len(industry_swot['threats'])} identified")
            
            # Company SWOT
            company_swot = swot_analyzer.generate_company_swot()
            print(f"\n{self.company_name.upper()} COMPANY SWOT:")
            print(f"  Strengths: {len(company_swot['strengths'])} identified")
            print(f"  Weaknesses: {len(company_swot['weaknesses'])} identified")
            print(f"  Opportunities: {len(company_swot['opportunities'])} identified")
            print(f"  Threats: {len(company_swot['threats'])} identified")
            
            self.swot = swot_analyzer
        
        except Exception as e:
            print(f"✗ Error generating SWOT: {e}")
            sys.exit(1)
    
    def _display_results(self):
        """Display analysis results."""
        print("\n📊 STEP 6: Results Summary")
        print("-" * 60)
        
        print(f"\n{'='*40}\nINCOME STATEMENT\n{'='*40}")
        print(self.statements["income_statement"].to_string(index=False))
        
        print(f"\n{'='*40}\nBALANCE SHEET\n{'='*40}")
        print(self.statements["balance_sheet"].to_string(index=False))
        
        print(f"\n{'='*40}\nRATIO SUMMARY\n{'='*40}")
        ra = RatioAnalysis(
            self.statements["income_statement"],
            self.statements["balance_sheet"]
        )
        print(ra.get_ratio_summary().to_string(index=False))
    
    def _export_reports(self):
        """Export analysis to Excel and other formats."""
        print("\n💾 STEP 7: Report Export")
        print("-" * 60)
        
        try:
            generator = ReportGenerator(
                company_name=self.company_name,
                industry=self.industry,
                statements=self.statements,
                ratios=self.ratios,
                swot_analyzer=self.swot,
                benchmark=self.benchmark
            )
            
            output_file = generator.export_to_excel()
            print(f"✓ Excel report exported: {output_file}")
            
        except Exception as e:
            print(f"⚠ Warning: Could not export report: {e}")


def main():
    """Main entry point."""
    try:
        cli = FinancialAnalysisCLI()
        cli.run()
    except KeyboardInterrupt:
        print("\n\n✗ Analysis cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n✗ Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
