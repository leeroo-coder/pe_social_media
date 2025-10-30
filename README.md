# PE Social Media - Web Data Integration with LLM

An intelligent web scraping and company scoring system that uses Large Language Models (LLMs) to automatically extract, aggregate, enrich, and score portfolio companies from private equity firm websites.

## Overview

This project is part of the **web_data_integration_llm** spinout program. It automates the complete process of discovering and evaluating portfolio companies from PE firm websites using:

- **LLM-Driven Parser Generation**: Automatically generates JavaScript extraction code by analyzing page structure
- **Self-Correcting Extraction**: Validates extracted data and retries with error feedback if validation fails
- **Adaptive Web Navigation**: Intelligently determines and executes navigation actions (pagination, infinite scroll, "Load More" buttons)
- **Parser Caching**: Saves and reuses successful parsers to reduce API costs and processing time
- **Data Enrichment**: Enriches company data with Crunchbase information
- **Investment Scoring**: Scores companies using LLM with web search against parsed criteria

## Features

- 🤖 **Autonomous Scraping**: LLM generates extraction code on-the-fly
- 🔄 **Self-Healing**: Automatically retries with error feedback when parsing fails
- 📊 **Smart Navigation**: Handles pagination, infinite scroll, and "Load More" buttons
- 💾 **Parser Caching**: 80-90% cost reduction on repeated scraping
- 🔍 **Data Enrichment**: Integrates with Crunchbase for company data
- 🎯 **Investment Scoring**: Evaluates companies against natural language criteria
- 🚫 **Loop Detection**: Multiple strategies to prevent infinite scraping

## Architecture

```
pe_social_media/
├── main.py                    # Entry point & pipeline orchestration
├── config.py                  # Configuration settings
├── models.py                  # Pydantic data models
├── src/
│   ├── orchestrator.py        # Main scraping workflow
│   ├── browser_manager.py     # Playwright + Bright Data
│   ├── parser_generator.py    # LLM parser generation
│   ├── parser_cache_manager.py # Parser caching
│   ├── navigation_strategy.py # Pagination handling
│   ├── results_collector.py   # Deduplication
│   ├── aggregate_all.py       # Portfolio aggregation
│   ├── scorer.py              # Company scoring
│   └── social_media_enricher/
│       ├── crunchbase_enricher.py
│       └── google_search.py
├── output/                    # Scraped data (JSON per URL)
├── aggregated/                # Combined & scored data
├── agent_output/              # Final CSV + config
└── parser_cache/              # Cached parsers
```

## Prerequisites

- Python 3.8+
- Anthropic API key (Claude 3.5 Sonnet)
- OpenAI API key (for scoring with web search)
- Bright Data proxy credentials
- Bright Data API key (for Crunchbase enrichment)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/leeroo-coder/pe_social_media.git
cd pe_social_media
```

2. Install dependencies:
```bash
pip install -r requirements.txt
playwright install chromium
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your API keys and credentials
```

## Configuration

Create a `.env` file with the following variables:

```bash
# LLM API
ANTHROPIC_API_KEY=sk-ant-...
OPENAI_API_KEY=sk-...

# Bright Data Proxy
BRIGHT_DATA_PROXY_HOST=brd.superproxy.io
BRIGHT_DATA_PROXY_PORT=22225
BRIGHT_DATA_PROXY_USER=your_user
BRIGHT_DATA_PROXY_PASSWORD=your_password

# Bright Data API (for enrichment)
BRIGHT_DATA_API_KEY=your_api_key
```

## Usage

### Complete Pipeline (Recommended)

```python
from main import complete_pipeline
import asyncio

urls = [
    "https://capman.com/private-equity/buyout/portfolio/",
    "https://capza.co/companies-listing/"
]

criteria = """
- Mission-critical B2B software
- 10-100M EUR revenue
- European focused business
"""

result = asyncio.run(complete_pipeline(
    urls=urls,
    filtering_criteria=criteria,
    max_companies=10
))

print(f"Scored {result['companies_scored']} companies")
```

### Individual Commands

```bash
# Run complete pipeline
python main.py pipeline

# Scrape a single URL
python main.py scrape https://example.com/portfolio

# Aggregate all scraped data
python main.py aggregate_all

# Score first 10 companies
python main.py score 10

# List cached parsers
python main.py list
```

## Performance

### Parser Caching Benefits

**Without Cache (First Run):**
- Parser generation: ~10-30 seconds per page
- Total time: 5-10 minutes per portfolio site

**With Cache (Subsequent Runs):**
- Parser execution: ~1-2 seconds per page
- Total time: 1-2 minutes per portfolio site
- **Cost savings: 80-90%**

### Parser Priority System

The system uses a 3-tier fallback strategy:

1. **Page 1 Parser** (Priority 1): Reuse extraction code from first page for pages 2+ (95% success rate, $0.00, ~1-2s)
2. **Cached Parser** (Priority 2): Use cached parser from previous runs (85% success rate, $0.00, ~1-2s)
3. **LLM Generation** (Priority 3): Generate new parser with Claude (90% success rate, $0.05-0.15, ~10-30s)

## Loop Detection

The system implements multiple strategies to prevent infinite scraping:

1. **URL-Based Detection**: Prevents revisiting same URLs
2. **Content Hash Detection**: Detects duplicate content from "Load More" buttons
3. **Consecutive Empty Page Detection**: Stops after 3 pages with no new items

## Success Criteria

- ✅ Successfully extract ≥90% of visible companies
- ✅ Parser generation success rate >80%
- ✅ Deduplication removes >95% of duplicates
- ✅ Processing time <30 minutes per portfolio site
- ✅ Enrichment adds value to >60% of records

## Documentation

For detailed documentation, see the wiki:
- [Workflow: web_data_integration_llm](https://acme.leeroo.com/wiki/Workflow:web_data_integration_llm)
- [Workflow: Web Integration Pipeline with LLM](https://de.leeroo.com/wiki/Workflow:_Web_Integration_Pipeline_with_LLM)

## Related Projects

- **web_data_integration_llm**: Original implementation ([GitHub](https://github.com/leeroo-coder/web_data_integration_llm))

## License

MIT License

## Contributing

Contributions are welcome! Please read the contributing guidelines before submitting PRs.

## Support

For issues and questions, please open a GitHub issue or contact the Data Engineering Team.
