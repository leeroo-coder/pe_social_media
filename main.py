"""
PE Social Media - Main Entry Point
Pipeline orchestration and CLI interface.
"""
import asyncio
import sys
from typing import List, Optional
from pathlib import Path
import time
from models import PipelineResult
from src.orchestrator import ScrapingOrchestrator
import config


async def complete_pipeline(
    urls: List[str],
    filtering_criteria: Optional[str] = None,
    max_companies: int = None
) -> PipelineResult:
    """
    Execute complete scraping, enrichment, and scoring pipeline.
    
    Args:
        urls: List of portfolio page URLs to scrape
        filtering_criteria: Natural language investment criteria
        max_companies: Maximum number of companies to score
    
    Returns:
        PipelineResult with execution statistics
    """
    start_time = time.time()
    
    print("\n" + "="*80)
    print("PE SOCIAL MEDIA - WEB DATA INTEGRATION PIPELINE")
    print("="*80)
    
    orchestrator = ScrapingOrchestrator()
    
    try:
        # Step 1: Scrape all URLs
        print("\n[STEP 1] Scraping portfolio pages...")
        all_companies = []
        for url in urls:
            companies = await orchestrator.scrape_url(url)
            all_companies.extend(companies)
        
        print(f"\n✓ Scraped {len(urls)} URLs, extracted {len(all_companies)} companies")
        
        # Step 2: Aggregate and deduplicate
        print("\n[STEP 2] Aggregating and deduplicating...")
        # TODO: Implement aggregation logic
        
        # Step 3: Enrich with Crunchbase
        print("\n[STEP 3] Enriching with Crunchbase data...")
        # TODO: Implement enrichment logic
        
        # Step 4: Score companies
        print("\n[STEP 4] Scoring companies against criteria...")
        # TODO: Implement scoring logic
        
        execution_time = time.time() - start_time
        
        result = PipelineResult(
            urls_scraped=len(urls),
            companies_extracted=len(all_companies),
            companies_enriched=0,
            companies_scored=0,
            execution_time=execution_time
        )
        
        print("\n" + "="*80)
        print("PIPELINE COMPLETE")
        print("="*80)
        print(f"URLs scraped: {result.urls_scraped}")
        print(f"Companies extracted: {result.companies_extracted}")
        print(f"Execution time: {result.execution_time:.2f}s")
        
        return result
        
    finally:
        await orchestrator.cleanup()


async def scrape_single_url(url: str):
    """Scrape a single URL."""
    orchestrator = ScrapingOrchestrator()
    try:
        companies = await orchestrator.scrape_url(url)
        print(f"\n✓ Extracted {len(companies)} companies")
        return companies
    finally:
        await orchestrator.cleanup()


def main():
    """CLI entry point."""
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python main.py pipeline              # Run complete pipeline")
        print("  python main.py scrape <url>          # Scrape single URL")
        print("  python main.py aggregate_all         # Aggregate all scraped data")
        print("  python main.py score <n>             # Score first N companies")
        print("  python main.py list                  # List cached parsers")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "pipeline":
        # Example URLs - replace with actual targets
        urls = [
            "https://capman.com/private-equity/buyout/portfolio/",
            "https://capza.co/companies-listing/"
        ]
        
        criteria = """
        - Mission-critical B2B software
        - 10-100M EUR revenue
        - European focused business
        """
        
        result = asyncio.run(complete_pipeline(urls=urls, filtering_criteria=criteria))
        
    elif command == "scrape" and len(sys.argv) > 2:
        url = sys.argv[2]
        asyncio.run(scrape_single_url(url))
        
    elif command == "aggregate_all":
        print("Aggregation not yet implemented")
        
    elif command == "score" and len(sys.argv) > 2:
        n = int(sys.argv[2])
        print(f"Scoring not yet implemented (would score {n} companies)")
        
    elif command == "list":
        print("Parser cache listing not yet implemented")
        
    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
