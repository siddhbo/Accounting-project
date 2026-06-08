# Financial Analysis & SWOT Tool

A comprehensive Python application for financial analysis and strategic assessment of companies within an industry. Ingests transaction data, generates financial statements, performs ratio analysis, and provides data-driven SWOT analysis.

## Features

✨ **Core Capabilities:**
- 📊 Multi-source data ingestion (CSV, Excel, SQLite Database)
- 📈 Automated financial statement generation (P&L, Balance Sheet, Cash Flow)
- 💹 Comprehensive ratio analysis (Liquidity, Profitability, Efficiency, Leverage)
- 🎯 Industry and company-level SWOT analysis
- 📋 Professional report generation (Excel, PDF)
- 🔄 Reusable across different companies and industries

## Quick Start

### Installation

```bash
# Clone or navigate to project directory
cd "c:\Users\siddh\Accounting project"

# Install dependencies
pip install -r requirements.txt
```

### Basic Usage

```bash
# Run the application
python main.py
```

The interactive CLI will guide you through:
1. **Enter company details** - Company name and industry selection
2. **Load transaction data** - Choose data source (CSV, Excel, Database, or sample)
3. **Generate statements** - Automatic financial statement creation
4. **Analyze ratios** - Industry benchmark comparison
5. **SWOT analysis** - Strategic insights
6. **Export reports** - Save to Excel with full analysis

## Project Structure

```
accounting_project/
├── main.py                      # Entry point
├── requirements.txt             # Python dependencies
├── src/
│   ├── __init__.py
│   ├── config.py               # Configuration & industry benchmarks
│   ├── cli_interface.py        # Interactive CLI workflow
│   ├── utils.py                # Utilities & report generation
│   └── modules/
│       ├── __init__.py
│       ├── data_ingestion.py   # Data loading & validation
│       ├── financial_statements.py  # Statement generation
│       ├── ratio_analysis.py   # Financial ratio calculations
│       └── swot_analysis.py    # SWOT analysis engine
├── sample_data/
│   └── create_samples.py       # Sample data generator
├── tests/
│   └── test_analysis.py        # Unit tests
└── reports/                    # Generated reports (created at runtime)
```

## Data Format

Expected transaction data columns:
```
- date: Transaction date (YYYY-MM-DD)
- account_code: Account identifier
- account_name: Account name
- debit: Debit amount (numeric)
- credit: Credit amount (numeric)
- description: Transaction description
- category: Account category (Revenue, COGS, Operating Expenses, etc.)
```

### Example CSV:
```
date,account_code,account_name,debit,credit,description,category
2023-01-01,1000,Sales Revenue,5000,0,Product Sales,Revenue
2023-01-02,2000,Raw Materials,0,2000,Material Cost,Cost of Goods Sold
```

## Supported Industries

Pre-configured industry benchmarks for:
- **Manufacturing** - Industrial production and assembly
- **Retail** - Wholesale and retail trade
- **Technology** - Software and IT services
- **Healthcare** - Medical services and pharmaceuticals
- **Finance** - Banking and financial services

*Custom benchmarks can be added in `src/config.py`*

## Financial Analysis Features

### Financial Statements
- **Income Statement** - Revenue, COGS, Gross Profit, Operating Income, Net Income
- **Balance Sheet** - Assets, Liabilities, Equity with validation
- **Cash Flow Statement** - Operating, Investing, Financing activities

### Ratio Analysis
**Liquidity Ratios:**
- Current Ratio
- Quick Ratio
- Cash Ratio

**Profitability Ratios:**
- Gross Profit Margin
- Operating Margin
- Net Profit Margin
- Return on Assets (ROA)
- Return on Equity (ROE)

**Efficiency Ratios:**
- Asset Turnover
- Receivables Turnover
- Inventory Turnover

**Leverage Ratios:**
- Debt-to-Equity
- Debt-to-Assets
- Interest Coverage
- Debt Ratio

### SWOT Analysis

**Industry-Level SWOT:**
- Market-wide strengths and weaknesses
- Industry trends and opportunities
- Sector-specific threats

**Company-Level SWOT:**
- Strengths: Ratios exceeding industry benchmarks
- Weaknesses: Ratios below industry benchmarks
- Opportunities: Improvement and growth areas
- Threats: Competitive and external risks

## Example Workflow

```python
from src.modules.data_ingestion import DataIngestion
from src.modules.financial_statements import FinancialStatements
from src.modules.ratio_analysis import RatioAnalysis
from src.modules.swot_analysis import SWOTAnalysis
from src.config import INDUSTRY_BENCHMARKS

# 1. Load data
ingestion = DataIngestion()
transactions = ingestion.load_csv("company_transactions.csv")
transactions = ingestion.clean_data()

# 2. Generate statements
statements = FinancialStatements(transactions, "Acme Corp")
income_stmt = statements.generate_income_statement()
balance_sheet = statements.generate_balance_sheet()

# 3. Calculate ratios
ratio_analyzer = RatioAnalysis(income_stmt, balance_sheet)
ratios = ratio_analyzer.calculate_all_ratios()

# 4. Generate SWOT
swot = SWOTAnalysis(
    "Acme Corp", 
    "manufacturing",
    ratios,
    INDUSTRY_BENCHMARKS["manufacturing"]
)
company_swot = swot.generate_company_swot()
```

## Report Output

Reports are generated in Excel format with sheets:
- Income Statement
- Balance Sheet
- Cash Flow Statement
- Ratio Summary
- Ratio vs Industry Benchmark Comparison
- SWOT Analysis

Location: `reports/` directory

## Testing

```bash
# Run unit tests
pytest tests/test_analysis.py -v

# Run with coverage
pytest tests/test_analysis.py --cov=src
```

## Configuration

Edit `src/config.py` to:
- Modify industry benchmarks
- Change report format preferences
- Adjust SWOT analysis thresholds
- Configure output directories

## Troubleshooting

**Issue: Import errors**
```bash
# Ensure you're in the project directory
cd "c:\Users\siddh\Accounting project"

# Reinstall dependencies
pip install -r requirements.txt --upgrade
```

**Issue: File not found when loading data**
- Verify file paths are absolute or relative to the project root
- Use forward slashes or double backslashes in paths

**Issue: Zero division errors**
- Check that transaction data includes all required categories
- Verify data has valid amounts (not all zeros)

## Advanced Features

### Custom Industry Benchmarks
```python
from src.config import INDUSTRY_BENCHMARKS

# Add custom industry
INDUSTRY_BENCHMARKS["custom_industry"] = {
    "current_ratio": 1.5,
    "gross_profit_margin": 0.35,
    # ... other ratios
}
```

### Generate Sample Data
```python
from src.utils import generate_sample_data

# Create test data
sample_transactions = generate_sample_data("manufacturing", days=365)
```

### Custom Report Generation
```python
from src.utils import ReportGenerator

generator = ReportGenerator(
    company_name="Test Corp",
    industry="technology",
    statements=statements,
    ratios=ratios,
    swot_analyzer=swot,
    benchmark=benchmark
)
output_file = generator.export_to_excel()
```

## Dependencies

- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **openpyxl** - Excel file handling
- **reportlab** - PDF generation
- **pytest** - Testing framework

## Future Enhancements

- [ ] Support for MySQL and PostgreSQL databases
- [ ] PDF report generation
- [ ] Multi-year trend analysis
- [ ] Predictive financial modeling
- [ ] Web-based UI dashboard
- [ ] Real-time data integration
- [ ] Advanced statistical analysis
- [ ] Industry comparison visualization

## Contributing

To extend this tool:
1. Add new ratio calculations in `ratio_analysis.py`
2. Create new report formats in `utils.py`
3. Add industry benchmarks in `config.py`
4. Create tests in `tests/`

## License

MIT License - See LICENSE file for details

## Support

For issues or questions:
1. Check troubleshooting section
2. Review code comments and docstrings
3. Run tests to verify installation
4. Check sample data generation

---

**Version**: 1.0.0  
**Last Updated**: 2024  
**Status**: Production Ready ✅
