# PE Social Media - Quick Start Guide

## 🚀 Getting Started in 5 Minutes

### 1. Clone the Repository

```bash
git clone https://github.com/leeroo-coder/pe_social_media.git
cd pe_social_media
```

### 2. Set Up Environment

```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Install Playwright browser
playwright install chromium
```

### 3. Configure API Keys

```bash
# Copy environment template
cp .env.example .env

# Edit .env with your API keys
nano .env  # or use your favorite editor
```

**Required API Keys**:
- `ANTHROPIC_API_KEY` - Get from https://console.anthropic.com/
- `OPENAI_API_KEY` - Get from https://platform.openai.com/
- `BRIGHT_DATA_PROXY_*` - Get from https://brightdata.com/
- `BRIGHT_DATA_API_KEY` - Get from https://brightdata.com/

### 4. Run Your First Scrape

```bash
# Scrape a single portfolio page
python main.py scrape https://capman.com/private-equity/buyout/portfolio/

# Run complete pipeline
python main.py pipeline
```

## 📋 Common Commands

### Scraping

```bash
# Scrape single URL
python main.py scrape <url>

# Example
python main.py scrape https://capza.co/companies-listing/
```

### Full Pipeline

```bash
# Run complete pipeline (scrape + aggregate + enrich + score)
python main.py pipeline
```

### Aggregation

```bash
# Aggregate all scraped data
python main.py aggregate_all
```

### Scoring

```bash
# Score first N companies
python main.py score 10
```

### Cache Management

```bash
# List cached parsers
python main.py list
```

## 🔧 Configuration

### Edit config.py

```python
# Scraping limits
MAX_PAGES = 50
MAX_PARSER_RETRIES = 3

# LLM models
LLM_MODEL = "claude-3-5-sonnet-20241022"
LLM_SCORING_MODEL = "gpt-4o"

# Browser settings
BROWSER_HEADLESS = True
BROWSER_TIMEOUT = 30000

# Enable/disable features
ENABLE_SCREENSHOTS = True
ENABLE_PARSER_CACHE = True
ENABLE_CRUNCHBASE_ENRICHMENT = True
```

## 📁 Project Structure

```
pe_social_media/
├── main.py                    # Entry point - start here
├── config.py                  # Configuration
├── models.py                  # Data models
├── src/
│   ├── orchestrator.py        # Main workflow
│   ├── browser_manager.py     # Browser automation
│   ├── parser_generator.py    # LLM parser generation
│   ├── navigation_strategy.py # Navigation logic
│   ├── parser_cache_manager.py # Caching
│   ├── results_collector.py   # Deduplication
│   ├── aggregate_all.py       # Aggregation
│   ├── scorer.py              # Scoring
│   └── social_media_enricher/
│       ├── crunchbase_enricher.py
│       └── google_search.py
└── output/                    # Scraped data
    ├── aggregated/            # Aggregated results
    ├── agent_output/          # Raw scraping output
    ├── parser_cache/          # Cached parsers
    ├── screenshots/           # Page screenshots
    └── pdfs/                  # Page PDFs
```

## 🎯 Example Workflow

### 1. Scrape Multiple PE Firms

```python
# Edit main.py to add your target URLs
urls = [
    "https://capman.com/private-equity/buyout/portfolio/",
    "https://capza.co/companies-listing/",
    "https://yourfirm.com/portfolio/"
]

# Run pipeline
python main.py pipeline
```

### 2. Define Investment Criteria

```python
criteria = """
- Mission-critical B2B software
- 10-100M EUR revenue
- European focused business
- Strong recurring revenue model
- Proven product-market fit
"""
```

### 3. Review Results

```bash
# Check aggregated data
cat output/aggregated/aggregated_portfolio.json

# Check scored companies
cat output/aggregated/scored_companies.json
```

## 🐛 Troubleshooting

### Issue: "Module not found"

```bash
# Ensure you're in the virtual environment
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "Playwright browser not found"

```bash
# Install Chromium browser
playwright install chromium
```

### Issue: "API key not found"

```bash
# Check .env file exists
ls -la .env

# Verify API keys are set
cat .env | grep API_KEY
```

### Issue: "Proxy connection failed"

```bash
# Test proxy configuration
curl -x http://USER:PASS@HOST:PORT https://lumtest.com/myip.json

# Check Bright Data dashboard for proxy status
```

## 📊 Performance Tips

### 1. Use Parser Cache

- First run: ~30s per page (LLM generation)
- Cached runs: ~3s per page (10x faster)
- Enable in config.py: `ENABLE_PARSER_CACHE = True`

### 2. Optimize Scraping

```python
# Reduce max pages for testing
MAX_PAGES = 10

# Disable screenshots for speed
ENABLE_SCREENSHOTS = False

# Increase browser timeout for slow sites
BROWSER_TIMEOUT = 60000
```

### 3. Parallel Processing

```python
# Score companies in parallel (future feature)
MAX_CONCURRENT_SCORING = 5
```

## 📚 Documentation

- **README.md** - Project overview and features
- **ARCHITECTURE.md** - System architecture and design
- **CONTRIBUTING.md** - Development guidelines
- **INITIALIZATION_SUMMARY.md** - Setup details

## 🔗 Useful Links

- **GitHub**: https://github.com/leeroo-coder/pe_social_media
- **Wiki**: https://acme.leeroo.com/wiki/Workflow:web_data_integration_llm
- **Anthropic**: https://docs.anthropic.com/claude/docs
- **OpenAI**: https://platform.openai.com/docs
- **Playwright**: https://playwright.dev/python/
- **Bright Data**: https://docs.brightdata.com/

## 💡 Tips

1. **Start Small**: Test with 1-2 URLs before running full pipeline
2. **Check Logs**: Monitor console output for errors and progress
3. **Review Cache**: Check `parser_cache/` for cached parsers
4. **Validate Data**: Review `output/` files for data quality
5. **Iterate**: Adjust config.py based on results

## 🆘 Getting Help

1. **Check Documentation**: Read README.md and ARCHITECTURE.md
2. **Search Issues**: https://github.com/leeroo-coder/pe_social_media/issues
3. **Create Issue**: Report bugs or request features
4. **Wiki**: Check wiki for detailed workflows

## 🎉 Success!

You're now ready to scrape, enrich, and score portfolio companies!

```bash
# Run your first pipeline
python main.py pipeline
```

Happy scraping! 🚀
