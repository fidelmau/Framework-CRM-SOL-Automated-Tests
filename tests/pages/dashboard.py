"""CRM Dashboard Page Object."""
from playwright.async_api import Page
from tests.pages.base_page import BasePage
from tests.utils.logger import logger

class CRMDashboard(BasePage):
    """Sol CRM Dashboard page."""
    
    # Locators
    BRAND_LOGO = "#brand-logo"
    DEMO_BUTTON = "#btn-load-demo"
    EXPORT_CSV_BUTTON = "#btn-export-csv"
    CLEAR_ALL_BUTTON = "#btn-clear-all"
    SEARCH_INPUT = "#search-input"
    KANBAN_BOARD = ".kanban-board"
    
    # KPI Metrics
    KPI_PIPELINE = "#kpi-pipeline"
    KPI_WON = "#kpi-won"
    KPI_RATE = "#kpi-rate"
    KPI_ACTIVE_COUNT = "#kpi-active-count"
    KPI_WON_COUNT = "#kpi-won-count"
    
    # Kanban Columns
    COLUMN_NUEVO = '[data-stage="Nuevo"]'
    COLUMN_CONTACTADO = '[data-stage="Contactado"]'
    COLUMN_PROPUESTA = '[data-stage="Propuesta"]'
    COLUMN_GANADO = '[data-stage="Ganado"]'
    COLUMN_PERDIDO = '[data-stage="Perdido"]'
    
    # Cards
    LEAD_CARD = ".lead-card"
    LEAD_NAME = ".lead-name"
    LEAD_COMPANY = ".lead-company"
    
    # Add Lead Button
    ADD_LEAD_BUTTON = "#btn-add-lead"
    
    async def load(self) -> None:
        """Load dashboard."""
        await self.goto()
        await self.wait_for_load()
        logger.info("Dashboard loaded successfully")
        
    async def load_demo_data(self) -> None:
        """Load demo data."""
        logger.info("Loading demo data...")
        await self.click(self.DEMO_BUTTON)
        await self.page.wait_for_timeout(1000)  # Wait for data to load
        
    async def search_lead(self, query: str) -> None:
        """Search for lead."""
        logger.info(f"Searching for: {query}")
        await self.fill(self.SEARCH_INPUT, query)
        await self.page.wait_for_timeout(500)
        
    async def clear_search(self) -> None:
        """Clear search."""
        await self.fill(self.SEARCH_INPUT, "")
        
    async def export_csv(self) -> None:
        """Export to CSV."""
        logger.info("Exporting to CSV...")
        # Handle download dialog
        async with self.page.expect_download() as download_info:
            await self.click(self.EXPORT_CSV_BUTTON)
        download = await download_info.value
        logger.info(f"Downloaded: {download.suggested_filename}")
        
    async def clear_all_data(self) -> None:
        """Clear all leads."""
        logger.info("Clearing all data...")
        await self.click(self.CLEAR_ALL_BUTTON)
        # Accept confirmation dialog
        await self.page.wait_for_timeout(500)
        
    async def get_kpi_pipeline_value(self) -> str:
        """Get pipeline KPI value."""
        return await self.get_text(self.KPI_PIPELINE)
        
    async def get_kpi_won_value(self) -> str:
        """Get won KPI value."""
        return await self.get_text(self.KPI_WON)
        
    async def get_kpi_rate_value(self) -> str:
        """Get conversion rate KPI value."""
        return await self.get_text(self.KPI_RATE)
        
    async def count_leads_in_stage(self, stage: str) -> int:
        """Count leads in specific stage."""
        stage_selector = f'[data-stage="{stage}"]'
        return await self.page.locator(f"{stage_selector} {self.LEAD_CARD}").count()
        
    async def get_lead_names_in_stage(self, stage: str) -> list:
        """Get all lead names in stage."""
        stage_selector = f'[data-stage="{stage}"]'
        names = await self.page.locator(f"{stage_selector} {self.LEAD_NAME}").all_text_contents()
        return [name.strip() for name in names if name.strip()]
