"""
Demo script - Showcases Financial Analysis Tool functionality.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / "src"))

from modules.data_ingestion import DataIngestion
from modules.financial_statements import FinancialStatements
from modules.ratio_analysis import RatioAnalysis
from modules.swot_analysis import SWOTAnalysis
from utils import generate_sample_data, ReportGenerator
from config import INDUSTRY_BENCHMARKS


def main():
    print("\n" + "="*70)
    print("  FINANCIAL ANALYSIS & SWOT TOOL - DEMO")
    print("="*70 + "\n")
    
    # Demo 1: Generate sample manufacturing data
    print("📊 DEMO 1: Generate Sample Data")
    print("-" * 70)
    
    industry = "manufacturing"
    company_name = "TechManufacturing Inc."
    
    print(f"Generating sample {industry} company data...")
    transactions = generate_sample_data(industry, days=365)
    print(f"✓ Generated {len(transactions)} transactions")
    print(f"  Date range: {transactions['date'].min().date()} to {transactions['date'].max().date()}")
    print(f"  Total debits: ${transactions['debit'].sum():,.2f}")
    print(f"  Total credits: ${transactions['credit'].sum():,.2f}")
    
    # Demo 2: Generate Financial Statements
    print("\n\n📈 DEMO 2: Generate Financial Statements")
    print("-" * 70)
    
    fs = FinancialStatements(transactions, company_name)
    statements = fs.get_all_statements()
    
    print("\n📊 INCOME STATEMENT (P&L)")
    income_df = statements["income_statement"]
    print(income_df.to_string(index=False))
    
    net_income = income_df[income_df["Line Item"] == "NET INCOME"]["Amount"].values[0]
    print(f"\nNet Income: ${net_income:,.2f}")
    
    print("\n\n💰 BALANCE SHEET (Snapshot)")
    balance_df = statements["balance_sheet"]
    print(balance_df.head(10).to_string(index=False))
    
    # Demo 3: Ratio Analysis
    print("\n\n💹 DEMO 3: Financial Ratio Analysis")
    print("-" * 70)
    
    ra = RatioAnalysis(statements["income_statement"], statements["balance_sheet"])
    ratios = ra.calculate_all_ratios()
    
    print("\n📊 KEY FINANCIAL RATIOS")
    ratio_summary = ra.get_ratio_summary()
    print(ratio_summary.to_string(index=False))
    
    # Demo 4: Industry Comparison
    print("\n\n🔍 DEMO 4: Industry Benchmark Comparison")
    print("-" * 70)
    
    benchmark = INDUSTRY_BENCHMARKS[industry]
    comparison = ra.compare_with_benchmark(benchmark)
    print(f"\n{company_name} vs {industry.upper()} Industry Benchmarks:")
    print(comparison.head(10).to_string(index=False))
    
    # Demo 5: SWOT Analysis
    print("\n\n🎯 DEMO 5: SWOT Analysis")
    print("-" * 70)
    
    swot_analyzer = SWOTAnalysis(company_name, industry, ratios, benchmark)
    
    # Industry SWOT
    print(f"\n🏭 {industry.upper()} INDUSTRY SWOT Analysis:")
    industry_swot = swot_analyzer.generate_industry_swot()
    
    print("\n✅ STRENGTHS:")
    for i, s in enumerate(industry_swot["strengths"][:2], 1):
        print(f"  {i}. {s}")
    
    print("\n⚠️  WEAKNESSES:")
    for i, w in enumerate(industry_swot["weaknesses"][:2], 1):
        print(f"  {i}. {w}")
    
    print("\n🚀 OPPORTUNITIES:")
    for i, o in enumerate(industry_swot["opportunities"][:2], 1):
        print(f"  {i}. {o}")
    
    print("\n🔴 THREATS:")
    for i, t in enumerate(industry_swot["threats"][:2], 1):
        print(f"  {i}. {t}")
    
    # Company SWOT
    print(f"\n\n🏢 {company_name.upper()} COMPANY SWOT Analysis:")
    company_swot = swot_analyzer.generate_company_swot()
    
    print("\n✅ STRENGTHS:")
    for i, s in enumerate(company_swot["strengths"][:3], 1):
        print(f"  {i}. {s}")
    
    print("\n⚠️  WEAKNESSES:")
    for i, w in enumerate(company_swot["weaknesses"][:3], 1):
        print(f"  {i}. {w}")
    
    print("\n🚀 OPPORTUNITIES:")
    for i, o in enumerate(company_swot["opportunities"][:2], 1):
        print(f"  {i}. {o}")
    
    print("\n🔴 THREATS:")
    for i, t in enumerate(company_swot["threats"][:2], 1):
        print(f"  {i}. {t}")
    
    # Demo 6: Export Report
    print("\n\n📋 DEMO 6: Export Report to Excel")
    print("-" * 70)
    
    try:
        generator = ReportGenerator(
            company_name=company_name,
            industry=industry,
            statements=statements,
            ratios=ratios,
            swot_analyzer=swot_analyzer,
            benchmark=benchmark
        )
        
        output_file = generator.export_to_excel()
        print(f"\n✓ Report exported successfully!")
        print(f"  Location: {output_file}")
        
    except Exception as e:
        print(f"⚠ Note: Excel export requires openpyxl. Error: {e}")
    
    # Summary
    print("\n\n" + "="*70)
    print("  DEMO COMPLETE")
    print("="*70)
    print(f"""
Key Findings for {company_name}:

Financial Health:
  • Net Income: ${net_income:,.2f}
  • Current Ratio: {ratios['liquidity']['current_ratio']:.2f}x
  • ROE: {ratios['profitability']['roe']:.2f}%

Industry Comparison:
  • Strengths: {len(company_swot['strengths'])} key areas outperforming industry
  • Weaknesses: {len(company_swot['weaknesses'])} areas below benchmark
  • Opportunities: {len(company_swot['opportunities'])} areas for improvement
  • Threats: {len(company_swot['threats'])} potential risks identified

Recommendation:
  → Review generated report for detailed analysis
  → Use findings to guide strategic planning
  → Monitor metrics against industry benchmarks quarterly
    """)
    
    print("\n✨ To run the interactive CLI, use: python main.py\n")


if __name__ == "__main__":
    main()
