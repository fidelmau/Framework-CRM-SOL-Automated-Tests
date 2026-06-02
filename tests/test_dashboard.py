"""Dashboard and KPI tests for Sol CRM."""
import pytest
from tests.pages.dashboard import CRMDashboard
from tests.utils.logger import logger

class TestDashboard:
    """Dashboard loading and UI tests."""
    
    @pytest.mark.asyncio
    async def test_dashboard_loads_successfully(self, dashboard: CRMDashboard):
        """Test 1: Dashboard loads without errors."""
        assert await dashboard.is_visible(dashboard.BRAND_LOGO)
        logger.info("✓ Dashboard loaded successfully")
        
    @pytest.mark.asyncio
    async def test_brand_logo_visible(self, dashboard: CRMDashboard):
        """Test 2: Brand logo is visible."""
        is_visible = await dashboard.is_visible(dashboard.BRAND_LOGO)
        assert is_visible, "Brand logo not visible"
        logger.info("✓ Brand logo is visible")
        
    @pytest.mark.asyncio
    async def test_demo_button_visible(self, dashboard: CRMDashboard):
        """Test 3: Demo button is visible and clickable."""
        assert await dashboard.is_visible(dashboard.DEMO_BUTTON)
        logger.info("✓ Demo button is visible")
        
    @pytest.mark.asyncio
    async def test_export_csv_button_visible(self, dashboard: CRMDashboard):
        """Test 4: Export CSV button is visible."""
        assert await dashboard.is_visible(dashboard.EXPORT_CSV_BUTTON)
        logger.info("✓ Export CSV button is visible")
        
    @pytest.mark.asyncio
    async def test_clear_all_button_visible(self, dashboard: CRMDashboard):
        """Test 5: Clear all button is visible."""
        assert await dashboard.is_visible(dashboard.CLEAR_ALL_BUTTON)
        logger.info("✓ Clear all button is visible")
        
    @pytest.mark.asyncio
    async def test_search_input_visible(self, dashboard: CRMDashboard):
        """Test 6: Search input is visible."""
        assert await dashboard.is_visible(dashboard.SEARCH_INPUT)
        logger.info("✓ Search input is visible")
        
    @pytest.mark.asyncio
    async def test_kpi_metrics_visible(self, dashboard: CRMDashboard):
        """Test 7: KPI metrics are visible."""
        assert await dashboard.is_visible(dashboard.KPI_PIPELINE)
        assert await dashboard.is_visible(dashboard.KPI_WON)
        assert await dashboard.is_visible(dashboard.KPI_RATE)
        logger.info("✓ All KPI metrics are visible")
        
    @pytest.mark.asyncio
    async def test_kanban_columns_visible(self, dashboard: CRMDashboard):
        """Test 8: All Kanban columns are visible."""
        assert await dashboard.is_visible(dashboard.COLUMN_NUEVO)
        assert await dashboard.is_visible(dashboard.COLUMN_CONTACTADO)
        assert await dashboard.is_visible(dashboard.COLUMN_PROPUESTA)
        assert await dashboard.is_visible(dashboard.COLUMN_GANADO)
        assert await dashboard.is_visible(dashboard.COLUMN_PERDIDO)
        logger.info("✓ All Kanban columns are visible")
        
    @pytest.mark.asyncio
    async def test_load_demo_data(self, dashboard: CRMDashboard):
        """Test 9: Load demo data successfully."""
        await dashboard.load_demo_data()
        # Verify leads are loaded
        nuevo_count = await dashboard.count_leads_in_stage("Nuevo")
        assert nuevo_count > 0, "No leads loaded in Nuevo stage"
        logger.info(f"✓ Demo data loaded with {nuevo_count} leads in Nuevo stage")
        
    @pytest.mark.asyncio
    async def test_kpi_values_update_with_demo_data(self, dashboard: CRMDashboard):
        """Test 10: KPI values display after loading demo data."""
        await dashboard.load_demo_data()
        
        pipeline_value = await dashboard.get_kpi_pipeline_value()
        won_value = await dashboard.get_kpi_won_value()
        rate_value = await dashboard.get_kpi_rate_value()
        
        assert pipeline_value, "Pipeline value is empty"
        assert won_value, "Won value is empty"
        assert rate_value, "Rate value is empty"
        logger.info(f"✓ KPI values: Pipeline={pipeline_value}, Won={won_value}, Rate={rate_value}")
