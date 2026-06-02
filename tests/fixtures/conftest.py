"""Pytest fixtures for Sol CRM tests."""
import pytest
from playwright.async_api import async_playwright, Browser, BrowserContext, Page
from tests.config import config
from tests.pages.dashboard import CRMDashboard
from tests.pages.lead_modal import LeadModal
from tests.utils.logger import logger

@pytest.fixture(scope="session")
async def browser():
    """Browser fixture."""
    async with async_playwright() as p:
        if config.BROWSER == "firefox":
            browser = await p.firefox.launch(headless=config.HEADLESS)
        elif config.BROWSER == "webkit":
            browser = await p.webkit.launch(headless=config.HEADLESS)
        else:
            browser = await p.chromium.launch(headless=config.HEADLESS)
        yield browser
        await browser.close()

@pytest.fixture
async def context(browser: Browser):
    """Browser context fixture."""
    context = await browser.new_context()
    yield context
    await context.close()

@pytest.fixture
async def page(context: BrowserContext):
    """Page fixture."""
    page = await context.new_page()
    yield page
    await page.close()

@pytest.fixture
async def dashboard(page: Page):
    """Dashboard page fixture."""
    dashboard = CRMDashboard(page)
    await dashboard.load()
    return dashboard

@pytest.fixture
async def lead_modal(page: Page):
    """Lead modal fixture."""
    return LeadModal(page)

@pytest.fixture(autouse=True)
async def log_test_info(request):
    """Log test information."""
    logger.info(f"\n{'='*60}")
    logger.info(f"Starting test: {request.node.name}")
    logger.info(f"{'='*60}")
    yield
    logger.info(f"Test completed: {request.node.name}")
