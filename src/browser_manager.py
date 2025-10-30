"""
Browser automation manager using Playwright with Bright Data proxies.
"""
from playwright.async_api import async_playwright, Browser, Page
import config


class BrowserManager:
    """Manages browser lifecycle and proxy configuration."""
    
    def __init__(self):
        self.playwright = None
        self.browser: Browser = None
        self.proxy_config = self._build_proxy_config()
    
    def _build_proxy_config(self) -> dict:
        """Build proxy configuration for Bright Data."""
        if not all([config.BRIGHT_DATA_PROXY_USER, config.BRIGHT_DATA_PROXY_PASSWORD]):
            return None
        
        return {
            "server": f"http://{config.BRIGHT_DATA_PROXY_HOST}:{config.BRIGHT_DATA_PROXY_PORT}",
            "username": config.BRIGHT_DATA_PROXY_USER,
            "password": config.BRIGHT_DATA_PROXY_PASSWORD
        }
    
    async def start(self):
        """Start browser instance."""
        self.playwright = await async_playwright().start()
        self.browser = await self.playwright.chromium.launch(
            headless=config.BROWSER_HEADLESS,
            proxy=self.proxy_config
        )
    
    async def new_page(self) -> Page:
        """Create a new browser page."""
        if not self.browser:
            await self.start()
        
        page = await self.browser.new_page()
        page.set_default_timeout(config.BROWSER_TIMEOUT)
        return page
    
    async def close(self):
        """Close browser and cleanup."""
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()
