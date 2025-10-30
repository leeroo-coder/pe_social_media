"""
Portfolio data aggregation module.
Combines scraped data from multiple sources with PE firm attribution.
"""
from typing import List, Dict
from pathlib import Path
import json
from models import CompanyData
import config


class PortfolioAggregator:
    """Aggregates portfolio data from multiple sources."""
    
    def __init__(self):
        self.output_dir = config.OUTPUT_DIR
        self.aggregated_dir = config.AGGREGATED_DIR
    
    def aggregate_all(self) -> Dict:
        """
        Aggregate all scraped data files.
        
        Returns:
            Dictionary with aggregated data and statistics
        """
        all_companies = []
        source_files = list(self.output_dir.glob("*.json"))
        
        print(f"Found {len(source_files)} source files")
        
        for file_path in source_files:
            with open(file_path, 'r') as f:
                data = json.load(f)
                
                # Extract PE firm from filename or metadata
                pe_firm = self._extract_pe_firm(file_path)
                
                # Add PE firm attribution to each company
                for company in data.get("companies", []):
                    company["pe_firm"] = pe_firm
                    all_companies.append(company)
        
        # Deduplicate
        unique_companies = self._deduplicate(all_companies)
        
        # Save aggregated data
        output_path = self.aggregated_dir / "aggregated_portfolio.json"
        with open(output_path, 'w') as f:
            json.dump({
                "total_companies": len(unique_companies),
                "companies": unique_companies
            }, f, indent=2)
        
        print(f"✓ Aggregated {len(unique_companies)} unique companies")
        print(f"✓ Saved to: {output_path}")
        
        return {
            "total_companies": len(unique_companies),
            "output_file": str(output_path)
        }
    
    def _extract_pe_firm(self, file_path: Path) -> str:
        """Extract PE firm name from file path."""
        # TODO: Implement proper PE firm extraction
        return file_path.stem
    
    def _deduplicate(self, companies: List[Dict]) -> List[Dict]:
        """Deduplicate companies by name and URL."""
        seen = set()
        unique = []
        
        for company in companies:
            key = f"{company.get('name', '').lower()}|{company.get('url', '').lower()}"
            if key not in seen:
                seen.add(key)
                unique.append(company)
        
        return unique
