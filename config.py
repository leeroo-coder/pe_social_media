"""
Configuration settings for PE Social Media scraping system.
"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Project Paths
BASE_DIR = Path(__file__).parent
OUTPUT_DIR = BASE_DIR / "output"
AGGREGATED_DIR = BASE_DIR / "aggregated"
AGENT_OUTPUT_DIR = BASE_DIR / "agent_output"
PARSER_CACHE_DIR = BASE_DIR / "parser_cache"
SCREENSHOTS_DIR = BASE_DIR / "screenshots"
PDFS_DIR = BASE_DIR / "pdfs"

# Create directories if they don't exist
for directory in [OUTPUT_DIR, AGGREGATED_DIR, AGENT_OUTPUT_DIR, PARSER_CACHE_DIR, SCREENSHOTS_DIR, PDFS_DIR]:
    directory.mkdir(exist_ok=True)

# API Keys
ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Bright Data Configuration
BRIGHT_DATA_PROXY_HOST = os.getenv("BRIGHT_DATA_PROXY_HOST", "brd.superproxy.io")
BRIGHT_DATA_PROXY_PORT = int(os.getenv("BRIGHT_DATA_PROXY_PORT", "22225"))
BRIGHT_DATA_PROXY_USER = os.getenv("BRIGHT_DATA_PROXY_USER")
BRIGHT_DATA_PROXY_PASSWORD = os.getenv("BRIGHT_DATA_PROXY_PASSWORD")
BRIGHT_DATA_API_KEY = os.getenv("BRIGHT_DATA_API_KEY")

# Scraping Configuration
MAX_PAGES = 50  # Maximum pages to scrape per site
MAX_PARSER_RETRIES = 3  # Parser generation retry limit
MAX_NAVIGATION_RETRIES = 3  # Navigation generation retry limit
MAX_CONSECUTIVE_EMPTY_PAGES = 3  # Stop after N pages with no new items

# Data Quality
MIN_QUALITY_THRESHOLD = 0.6  # 60% of required fields must be present

# LLM Configuration
HTML_TRUNCATE_CHARS = 50000  # Max HTML sent to LLM
LLM_MODEL = "claude-3-5-sonnet-20241022"  # Anthropic model for parser generation
LLM_SCORING_MODEL = "gpt-4o-mini"  # OpenAI model for scoring

# Visual Context
ENABLE_SCREENSHOTS = True
SCREENSHOT_FORMAT = "pdf"  # or "png"

# Parser Cache Configuration
ENABLE_PARSER_CACHE = True
PARSER_CACHE_REGISTRY = PARSER_CACHE_DIR / "registry.json"

# Browser Configuration
BROWSER_HEADLESS = True
BROWSER_TIMEOUT = 30000  # 30 seconds
PAGE_LOAD_TIMEOUT = 60000  # 60 seconds

# Enrichment Configuration
ENABLE_CRUNCHBASE_ENRICHMENT = True
CRUNCHBASE_MAX_WAIT_TIME = 30  # seconds

# Scoring Configuration
MAX_COMPANIES_TO_SCORE = 10  # Default number of companies to score
ENABLE_WEB_SEARCH = True  # Enable web search for scoring

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
