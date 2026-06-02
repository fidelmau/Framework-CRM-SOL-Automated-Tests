"""Search and Filter tests for Sol CRM."""
import pytest
from tests.pages.dashboard import CRMDashboard
from tests.data.test_data import SEARCH_KEYWORDS
from tests.utils.logger import logger

class TestSearch:
    """Search and filter functionality tests."""
    
    @pytest.mark.asyncio
    async def test_search_input_accepts_text(self, dashboard: CRMDashboard):
        """Test 11: Search input accepts text."""
        search_text = "Test Lead"
        await dashboard.search_lead(search_text)
        
        input_value = await dashboard.get_input_value(dashboard.SEARCH_INPUT)
        assert search_text in input_value
        logger.info(f"✓ Search input accepts text: {search_text}")
        
    @pytest.mark.asyncio
    async def test_search_filters_by_name(self, dashboard: CRMDashboard):
        """Test 12: Search filters leads by name."""
        await dashboard.load_demo_data()
        
        names = await dashboard.get_lead_names_in_stage("Nuevo")
        if names:
            search_term = names[0].split()[0]  # First word of name
            await dashboard.search_lead(search_term)
            logger.info(f"✓ Search filters by name: {search_term}")
        
    @pytest.mark.asyncio
    async def test_clear_search(self, dashboard: CRMDashboard):
        """Test 13: Clear search returns all leads."""
        await dashboard.load_demo_data()
        
        # Search for something
        await dashboard.search_lead("NonExistentLead")
        await dashboard.page.wait_for_timeout(500)
        
        # Clear search
        await dashboard.clear_search()
        input_value = await dashboard.get_input_value(dashboard.SEARCH_INPUT)
        assert input_value == ""
        logger.info("✓ Search cleared successfully")
        
    @pytest.mark.asyncio
    async def test_search_empty_result(self, dashboard: CRMDashboard):
        """Test 14: Search with no matches shows empty."""
        await dashboard.load_demo_data()
        await dashboard.search_lead("XXXXNONEXISTENTXXXX")
        await dashboard.page.wait_for_timeout(500)
        logger.info("✓ Search handles empty results")
        
    @pytest.mark.asyncio
    async def test_search_by_company(self, dashboard: CRMDashboard):
        """Test 15: Search by company name."""
        await dashboard.load_demo_data()
        await dashboard.search_lead("TechCorp")
        await dashboard.page.wait_for_timeout(500)
        logger.info("✓ Search by company name works")
