"""Base Page Object for all pages."""
from typing import Optional
from playwright.async_api import Page, Browser, BrowserContext
from tests.config import config
from tests.utils.logger import logger

class BasePage:
    """Base class for page objects."""
    
    def __init__(self, page: Page):
        """Initialize page."""
        self.page = page
        self.base_url = config.BASE_URL
        
    async def goto(self, url: str = "") -> None:
        """Navigate to URL."""
        full_url = self.base_url + url if url else self.base_url
        logger.info(f"Navigating to: {full_url}")
        await self.page.goto(full_url, wait_until="networkidle")
        
    async def wait_for_load(self) -> None:
        """Wait for page to load."""
        await self.page.wait_for_load_state("networkidle")
        
    async def click(self, selector: str) -> None:
        """Click element."""
        logger.debug(f"Clicking: {selector}")
        await self.page.click(selector)
        
    async def fill(self, selector: str, text: str) -> None:
        """Fill input field."""
        logger.debug(f"Filling {selector} with: {text}")
        await self.page.fill(selector, text)
        
    async def is_visible(self, selector: str) -> bool:
        """Check if element is visible."""
        return await self.page.is_visible(selector)
        
    async def get_text(self, selector: str) -> str:
        """Get element text."""
        return await self.page.text_content(selector)
        
    async def get_input_value(self, selector: str) -> str:
        """Get input field value."""
        return await self.page.input_value(selector)
        
    async def select_option(self, selector: str, value: str) -> None:
        """Select option from dropdown."""
        logger.debug(f"Selecting {value} from {selector}")
        await self.page.select_option(selector, value)
        
    async def screenshot(self, name: str) -> None:
        """Take screenshot."""
        filename = f"tests/reports/{name}.png"
        await self.page.screenshot(path=filename)
        logger.info(f"Screenshot saved: {filename}")
