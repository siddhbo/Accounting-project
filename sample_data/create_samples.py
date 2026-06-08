"""
Sample test data: Manufacturing company transaction records.
"""

import pandas as pd
from datetime import datetime, timedelta
import random

def create_manufacturing_sample():
    """Create sample manufacturing company data."""
    
    transactions = []
    start_date = datetime(2023, 1, 1)
    
    # Revenue transactions (2-3 per week)
    for week in range(52):
        for _ in range(random.randint(2, 3)):
            transactions.append({
                'date': start_date + timedelta(days=week*7 + random.randint(0, 6)),
                'account_code': '1000',
                'account_name': 'Sales Revenue',
                'debit': random.uniform(5000, 15000),
                'credit': 0,
                'description': 'Product Sales',
                'category': 'Revenue'
            })
    
    # COGS (weekly)
    for week in range(52):
        date = start_date + timedelta(days=week*7)
        transactions.extend([
            {
                'date': date,
                'account_code': '2000',
                'account_name': 'Raw Materials',
                'debit': 0,
                'credit': random.uniform(2000, 6000),
                'description': 'Raw Material Usage',
                'category': 'Cost of Goods Sold'
            },
            {
                'date': date + timedelta(days=1),
                'account_code': '2001',
                'account_name': 'Direct Labor',
                'debit': 0,
                'credit': random.uniform(3000, 7000),
                'description': 'Manufacturing Labor',
                'category': 'Cost of Goods Sold'
            }
        ])
    
    # Operating Expenses (monthly)
    for month in range(12):
        date = start_date + timedelta(days=month*30)
        transactions.extend([
            {
                'date': date,
                'account_code': '3000',
                'account_name': 'Salaries & Wages',
                'debit': 0,
                'credit': 25000,
                'description': 'Monthly Salaries',
                'category': 'Operating Expenses'
            },
            {
                'date': date + timedelta(days=5),
                'account_code': '3001',
                'account_name': 'Rent',
                'debit': 0,
                'credit': 8000,
                'description': 'Factory Rent',
                'category': 'Operating Expenses'
            },
            {
                'date': date + timedelta(days=10),
                'account_code': '3002',
                'account_name': 'Utilities',
                'debit': 0,
                'credit': 3000,
                'description': 'Electric & Water',
                'category': 'Operating Expenses'
            }
        ])
    
    # Assets
    transactions.append({
        'date': start_date,
        'account_code': '1100',
        'account_name': 'Cash',
        'debit': 100000,
        'credit': 0,
        'description': 'Opening Cash Balance',
        'category': 'Current Assets'
    })
    
    transactions.append({
        'date': start_date,
        'account_code': '1200',
        'account_name': 'Equipment',
        'debit': 500000,
        'credit': 0,
        'description': 'Factory Equipment',
        'category': 'Non-Current Assets'
    })
    
    # Liabilities
    transactions.append({
        'date': start_date,
        'account_code': '2100',
        'account_name': 'Accounts Payable',
        'debit': 0,
        'credit': 150000,
        'description': 'Opening Payables',
        'category': 'Current Liabilities'
    })
    
    transactions.append({
        'date': start_date,
        'account_code': '2200',
        'account_name': 'Long-term Debt',
        'debit': 0,
        'credit': 300000,
        'description': 'Equipment Loan',
        'category': 'Non-Current Liabilities'
    })
    
    # Equity
    transactions.append({
        'date': start_date,
        'account_code': '3100',
        'account_name': "Owner's Capital",
        'debit': 0,
        'credit': 250000,
        'description': 'Initial Investment',
        'category': 'Equity'
    })
    
    # Interest Expense (quarterly)
    for quarter in range(4):
        transactions.append({
            'date': start_date + timedelta(days=quarter*91),
            'account_code': '4000',
            'account_name': 'Interest Expense',
            'debit': 0,
            'credit': 7500,
            'description': 'Quarterly Interest',
            'category': 'Interest Expense'
        })
    
    # Taxes (annual)
    transactions.append({
        'date': start_date + timedelta(days=365),
        'account_code': '5000',
        'account_name': 'Income Tax',
        'debit': 0,
        'credit': 50000,
        'description': 'Annual Tax Provision',
        'category': 'Taxes'
    })
    
    df = pd.DataFrame(transactions)
    df['date'] = pd.to_datetime(df['date'])
    df = df.sort_values('date').reset_index(drop=True)
    
    return df

if __name__ == "__main__":
    df = create_manufacturing_sample()
    df.to_csv('manufacturing_sample.csv', index=False)
    print(f"Created sample data with {len(df)} transactions")
