"""
Data Ingestion Module - Loads and validates financial transaction data.
Supports CSV, Excel, and database sources.
"""

import pandas as pd
from pathlib import Path
from datetime import datetime
import sqlite3


class DataIngestion:
    """Handle data loading from various sources."""
    
    REQUIRED_COLUMNS = ['date', 'account_code', 'account_name', 'debit', 'credit', 'description', 'category']
    
    def __init__(self, source_path: str = None, source_type: str = None):
        """
        Initialize data ingestion.
        
        Args:
            source_path: Path to data file (CSV/Excel) or database connection string
            source_type: Type of source - 'csv', 'excel', or 'database'
        """
        self.source_path = source_path
        self.source_type = source_type
        self.data = None
        
    def load_csv(self, file_path: str) -> pd.DataFrame:
        """Load data from CSV file."""
        try:
            df = pd.read_csv(file_path)
            self._validate_data(df)
            self.data = df
            print(f"✓ Loaded {len(df)} transactions from CSV")
            return df
        except FileNotFoundError:
            print(f"✗ File not found: {file_path}")
            raise
        except Exception as e:
            print(f"✗ Error loading CSV: {e}")
            raise
    
    def load_excel(self, file_path: str, sheet_name: str = 0) -> pd.DataFrame:
        """Load data from Excel file."""
        try:
            df = pd.read_excel(file_path, sheet_name=sheet_name)
            self._validate_data(df)
            self.data = df
            print(f"✓ Loaded {len(df)} transactions from Excel")
            return df
        except FileNotFoundError:
            print(f"✗ File not found: {file_path}")
            raise
        except Exception as e:
            print(f"✗ Error loading Excel: {e}")
            raise
    
    def load_database(self, db_path: str, query: str) -> pd.DataFrame:
        """Load data from SQLite database."""
        try:
            conn = sqlite3.connect(db_path)
            df = pd.read_sql_query(query, conn)
            conn.close()
            self._validate_data(df)
            self.data = df
            print(f"✓ Loaded {len(df)} transactions from database")
            return df
        except Exception as e:
            print(f"✗ Error loading from database: {e}")
            raise
    
    def _validate_data(self, df: pd.DataFrame) -> bool:
        """Validate that data contains required columns."""
        missing_cols = set(self.REQUIRED_COLUMNS) - set(df.columns)
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")
        
        # Convert date to datetime
        try:
            df['date'] = pd.to_datetime(df['date'])
        except Exception as e:
            raise ValueError(f"Invalid date format: {e}")
        
        # Ensure numeric columns
        df['debit'] = pd.to_numeric(df['debit'], errors='coerce').fillna(0)
        df['credit'] = pd.to_numeric(df['credit'], errors='coerce').fillna(0)
        
        if df[['debit', 'credit']].isna().any().any():
            raise ValueError("Invalid numeric values in debit/credit columns")
        
        return True
    
    def clean_data(self) -> pd.DataFrame:
        """Clean and prepare data for analysis."""
        if self.data is None:
            raise ValueError("No data loaded. Call load_csv(), load_excel(), or load_database() first.")
        
        df = self.data.copy()
        
        # Remove rows where both debit and credit are zero
        df = df[(df['debit'] != 0) | (df['credit'] != 0)]
        
        # Sort by date
        df = df.sort_values('date').reset_index(drop=True)
        
        print(f"✓ Data cleaned: {len(df)} valid transactions")
        return df
    
    def get_data(self) -> pd.DataFrame:
        """Get the loaded and cleaned data."""
        if self.data is None:
            raise ValueError("No data loaded.")
        return self.data.copy()
    
    def get_summary(self) -> dict:
        """Get summary statistics of loaded data."""
        if self.data is None:
            return {}
        
        df = self.data
        return {
            "total_records": len(df),
            "date_range": f"{df['date'].min()} to {df['date'].max()}",
            "total_debits": df['debit'].sum(),
            "total_credits": df['credit'].sum(),
            "unique_accounts": df['account_code'].nunique(),
            "categories": df['category'].unique().tolist()
        }
