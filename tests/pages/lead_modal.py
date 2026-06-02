"""Lead Modal Page Object."""
from playwright.async_api import Page
from tests.pages.base_page import BasePage
from tests.utils.logger import logger

class LeadModal(BasePage):
    """Lead creation/edit modal."""
    
    # Locators
    MODAL = ".lead-modal"
    NAME_INPUT = "[name='lead-name']"
    COMPANY_INPUT = "[name='lead-company']"
    EMAIL_INPUT = "[name='lead-email']"
    PHONE_INPUT = "[name='lead-phone']"
    BUDGET_INPUT = "[name='lead-budget']"
    NOTES_INPUT = "[name='lead-notes']"
    STAGE_SELECT = "[name='lead-stage']"
    
    SAVE_BUTTON = ".btn-save-lead"
    CANCEL_BUTTON = ".btn-cancel-lead"
    DELETE_BUTTON = ".btn-delete-lead"
    
    CLOSE_BUTTON = ".modal-close"
    
    async def is_open(self) -> bool:
        """Check if modal is open."""
        return await self.is_visible(self.MODAL)
        
    async def fill_lead_form(self, name: str, company: str, email: str, 
                            phone: str, budget: str, stage: str = "Nuevo",
                            notes: str = "") -> None:
        """Fill lead form."""
        logger.info(f"Filling form for lead: {name}")
        
        await self.fill(self.NAME_INPUT, name)
        await self.fill(self.COMPANY_INPUT, company)
        await self.fill(self.EMAIL_INPUT, email)
        await self.fill(self.PHONE_INPUT, phone)
        await self.fill(self.BUDGET_INPUT, budget)
        
        if notes:
            await self.fill(self.NOTES_INPUT, notes)
            
        if stage != "Nuevo":
            await self.select_option(self.STAGE_SELECT, stage)
            
    async def save_lead(self) -> None:
        """Save lead."""
        logger.info("Saving lead...")
        await self.click(self.SAVE_BUTTON)
        await self.page.wait_for_timeout(1000)  # Wait for save
        
    async def cancel(self) -> None:
        """Cancel modal."""
        logger.info("Canceling modal...")
        await self.click(self.CANCEL_BUTTON)
        
    async def close(self) -> None:
        """Close modal."""
        await self.click(self.CLOSE_BUTTON)
        
    async def delete_lead(self) -> None:
        """Delete lead."""
        logger.info("Deleting lead...")
        await self.click(self.DELETE_BUTTON)
        # Accept confirmation if present
        await self.page.wait_for_timeout(1000)
        
    async def get_form_values(self) -> dict:
        """Get current form values."""
        return {
            "name": await self.get_input_value(self.NAME_INPUT),
            "company": await self.get_input_value(self.COMPANY_INPUT),
            "email": await self.get_input_value(self.EMAIL_INPUT),
            "phone": await self.get_input_value(self.PHONE_INPUT),
            "budget": await self.get_input_value(self.BUDGET_INPUT),
            "notes": await self.get_input_value(self.NOTES_INPUT),
        }
