"""
Pydantic models for data validation and schema definition.
"""
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, HttpUrl


class CompanyData(BaseModel):
    """Schema for extracted company data."""
    name: str = Field(..., description="Company name")
    url: Optional[str] = Field(None, description="Company website URL")
    description: Optional[str] = Field(None, description="Company description")
    logo: Optional[str] = Field(None, description="Company logo URL")
    location: Optional[str] = Field(None, description="Company location")
    industry: Optional[str] = Field(None, description="Company industry/sector")
    
    class Config:
        extra = "allow"  # Allow additional fields


class PageSnapshot(BaseModel):
    """Snapshot of a web page for LLM context."""
    url: str
    html_digest: str
    visible_text: str
    element_counts: Dict[str, int]
    content_hash: str
    screenshot_path: Optional[str] = None
    pdf_path: Optional[str] = None


class ParserResult(BaseModel):
    """Result from parser execution."""
    extraction_code: str
    results: List[CompanyData]
    is_valid: bool
    error_message: Optional[str] = None


class NavigationAction(BaseModel):
    """Navigation action to execute."""
    type: str = Field(..., description="Action type: 'click', 'scroll', 'goto', or 'none'")
    selector: Optional[str] = Field(None, description="CSS selector for click action")
    url: Optional[str] = Field(None, description="URL for goto action")
    reasoning: Optional[str] = Field(None, description="LLM reasoning for this action")


class CachedParser(BaseModel):
    """Cached parser information."""
    parser_id: str
    url_pattern: str
    domain: str
    extraction_code: str
    navigation_code: Optional[str] = None
    schema_hash: str
    created_at: str
    last_used: str
    successful_uses: int = 0
    total_uses: int = 0
    
    @property
    def success_rate(self) -> float:
        """Calculate parser success rate."""
        if self.total_uses == 0:
            return 0.0
        return self.successful_uses / self.total_uses


class CrunchbaseData(BaseModel):
    """Crunchbase enrichment data."""
    crunchbase_url: Optional[str] = None
    founded_year: Optional[int] = None
    employee_count: Optional[str] = None
    total_funding: Optional[str] = None
    last_funding_type: Optional[str] = None
    industries: Optional[List[str]] = None
    headquarters_location: Optional[str] = None


class ScoredCompany(BaseModel):
    """Company with investment score."""
    company_data: CompanyData
    crunchbase_data: Optional[CrunchbaseData] = None
    score: Optional[float] = Field(None, ge=0, le=10, description="Investment score 0-10")
    reasoning: Optional[str] = Field(None, description="Scoring reasoning")
    pe_firm: Optional[str] = Field(None, description="Source PE firm")


class PipelineResult(BaseModel):
    """Result from complete pipeline execution."""
    urls_scraped: int
    companies_extracted: int
    companies_enriched: int
    companies_scored: int
    output_file: Optional[str] = None
    config_file: Optional[str] = None
    execution_time: float
