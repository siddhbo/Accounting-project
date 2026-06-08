"""
Main entry point for the Financial Analysis & SWOT Tool.
"""

import sys
from pathlib import Path

# Add src to Python path
project_root = Path(__file__).parent
sys.path.insert(0, str(project_root))

from src.cli_interface import main

if __name__ == "__main__":
    main()
