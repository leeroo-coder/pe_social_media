"""
Results collection and deduplication.
"""
from typing import List, Set
from models import CompanyData


class ResultsCollector:
    """Collects and deduplicates scraped results."""
    
    def __init__(self):
        self.all_results: List[CompanyData] = []
        self.seen_companies: Set[str] = set()
    
    def add_results(self, results: List[CompanyData]) -> int:
        """
        Add results and deduplicate.
        
        Args:
            results: List of CompanyData objects
        
        Returns:
            Number of new (non-duplicate) items added
        """
        new_items = 0
        
        for company in results:
            company_key = self._normalize_company_key(company)
            
            if company_key not in self.seen_companies:
                self.all_results.append(company)
                self.seen_companies.add(company_key)
                new_items += 1
        
        return new_items
    
    def _normalize_company_key(self, company: CompanyData) -> str:
        """Create normalized key for deduplication."""
        # Normalize company name and URL
        name = company.name.lower().strip()
        url = company.url.lower().strip() if company.url else ""
        
        # Remove common suffixes
        for suffix in [" inc", " ltd", " llc", " gmbh", " ag"]:
            if name.endswith(suffix):
                name = name[:-len(suffix)].strip()
        
        return f"{name}|{url}"
    
    def get_all_results(self) -> List[CompanyData]:
        """Get all collected results."""
        return self.all_results
    
    def get_count(self) -> int:
        """Get total count of unique companies."""
        return len(self.all_results)
