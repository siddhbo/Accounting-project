"""
SWOT Analysis Module - Generates industry and company-level SWOT analysis.
"""

import pandas as pd
from typing import Dict, List
from src.config import SWOT_THRESHOLD_PERCENT


class SWOTAnalysis:
    """Generate SWOT analysis based on financial metrics."""
    
    def __init__(self, company_name: str, industry: str, ratios: Dict, 
                 benchmark: Dict, threshold: float = SWOT_THRESHOLD_PERCENT):
        """
        Initialize SWOT analysis.
        
        Args:
            company_name: Name of the company
            industry: Industry type
            ratios: Company's calculated ratios
            benchmark: Industry benchmark ratios
            threshold: Percentage difference threshold for classification
        """
        self.company_name = company_name
        self.industry = industry
        self.ratios = ratios
        self.benchmark = benchmark
        self.threshold = threshold
    
    def generate_industry_swot(self) -> Dict[str, List[str]]:
        """Generate industry-level SWOT analysis."""
        swot = {
            "strengths": self._get_industry_strengths(),
            "weaknesses": self._get_industry_weaknesses(),
            "opportunities": self._get_industry_opportunities(),
            "threats": self._get_industry_threats()
        }
        return swot
    
    def generate_company_swot(self) -> Dict[str, List[str]]:
        """Generate company-level SWOT analysis based on ratio performance."""
        
        strengths = []
        weaknesses = []
        
        # Flatten ratios for comparison
        all_ratios = {}
        for category, ratio_dict in self.ratios.items():
            all_ratios.update(ratio_dict)
        
        # Compare each ratio with benchmark
        for ratio_name, value in all_ratios.items():
            if ratio_name in self.benchmark:
                benchmark_val = self.benchmark[ratio_name]
                variance = ((value - benchmark_val) / benchmark_val * 100) if benchmark_val != 0 else 0
                
                if variance > self.threshold:
                    strengths.append(
                        f"{ratio_name.replace('_', ' ').title()}: {value:.2f} "
                        f"(+{variance:.1f}% vs industry avg)"
                    )
                elif variance < -self.threshold:
                    weaknesses.append(
                        f"{ratio_name.replace('_', ' ').title()}: {value:.2f} "
                        f"({variance:.1f}% vs industry avg)"
                    )
        
        swot = {
            "strengths": strengths if strengths else ["Competitive performance in several metrics"],
            "weaknesses": weaknesses if weaknesses else ["Areas for improvement identified"],
            "opportunities": self._get_company_opportunities(),
            "threats": self._get_company_threats()
        }
        
        return swot
    
    def _get_industry_strengths(self) -> List[str]:
        """Generate industry strengths."""
        return [
            f"Growing sector within {self.industry} industry",
            "Market consolidation potential",
            f"Established {self.industry} market with proven demand",
            "Integration opportunities with complementary services"
        ]
    
    def _get_industry_weaknesses(self) -> List[str]:
        """Generate industry weaknesses."""
        return [
            f"{self.industry} industry showing moderate margins",
            "Capital intensity of sector",
            "Competitive pricing pressures",
            "Regulatory compliance costs"
        ]
    
    def _get_industry_opportunities(self) -> List[str]:
        """Generate industry opportunities."""
        return [
            f"Digital transformation in {self.industry} sector",
            "Emerging market expansion",
            "Cost optimization through technology",
            "New product/service development",
            "M&A and consolidation opportunities"
        ]
    
    def _get_industry_threats(self) -> List[str]:
        """Generate industry threats."""
        return [
            "Economic downturn impact on demand",
            "Rising input/operational costs",
            "Increased competition from new entrants",
            f"Regulatory changes affecting {self.industry} operations",
            "Supply chain disruptions"
        ]
    
    def _get_company_opportunities(self) -> List[str]:
        """Generate company-specific opportunities."""
        return [
            "Operational efficiency improvements",
            "Market share expansion in high-margin segments",
            "Strategic partnerships to reduce costs",
            "Innovation in products/services",
            "Geographic or vertical market expansion"
        ]
    
    def _get_company_threats(self) -> List[str]:
        """Generate company-specific threats."""
        return [
            "Competitive pressure from larger players",
            "Changing customer preferences",
            "Supply chain dependency risks",
            "Key personnel retention",
            "Technology obsolescence"
        ]
    
    def get_swot_report(self) -> pd.DataFrame:
        """Generate comprehensive SWOT report."""
        company_swot = self.generate_company_swot()
        
        data = []
        max_items = max(len(v) for v in company_swot.values())
        
        for i in range(max_items):
            row = {}
            for category in ["strengths", "weaknesses", "opportunities", "threats"]:
                items = company_swot[category]
                row[category.title()] = items[i] if i < len(items) else ""
            data.append(row)
        
        return pd.DataFrame(data)
