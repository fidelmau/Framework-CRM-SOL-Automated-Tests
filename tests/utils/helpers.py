"""Helper utilities for testing."""
import time
from typing import Optional
from playwright.async_api import Page

async def wait_for_element(page: Page, selector: str, timeout: int = 10000) -> bool:
    """Wait for element to be visible."""
    try:
        await page.wait_for_selector(selector, timeout=timeout)
        return True
    except Exception:
        return False

async def take_screenshot(page: Page, name: str) -> None:
    """Take screenshot with timestamp."""
    timestamp = int(time.time() * 1000)
    filename = f"tests/reports/screenshot_{name}_{timestamp}.png"
    await page.screenshot(path=filename)

async def get_element_text(page: Page, selector: str) -> str:
    """Get text content of element."""
    try:
        return await page.text_content(selector)
    except Exception:
        return ""

async def is_element_visible(page: Page, selector: str) -> bool:
    """Check if element is visible."""
    try:
        return await page.is_visible(selector)
    except Exception:
        return False

async def count_elements(page: Page, selector: str) -> int:
    """Count elements matching selector."""
    try:
        return await page.locator(selector).count()
    except Exception:
        return 0

async def clear_input_field(page: Page, selector: str) -> None:
    """Clear input field."""
    await page.click(selector)
    await page.keyboard.press("Control+A")
    await page.keyboard.press("Delete")
