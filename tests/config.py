"""Configuration management for Sol CRM testing framework."""
import os
from dataclasses import dataclass
from typing import Optional

@dataclass
class Config:
    """Test configuration settings."""
    BASE_URL: str = "http://localhost:5173"
    HEADLESS: bool = False
    SLOW_MO: int = 0  # milliseconds to slow down
    TIMEOUT: int = 30000  # milliseconds
    SCREENSHOT_ON_FAILURE: bool = True
    VIDEO_ON_FAILURE: bool = True
    TRACE_ON_FAILURE: bool = True
    BROWSER: str = "chromium"  # chromium, firefox, webkit
    
    @staticmethod
    def from_env() -> 'Config':
        """Load configuration from environment variables."""
        config = Config()
        config.BASE_URL = os.getenv("CRMS_BASE_URL", config.BASE_URL)
        config.HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
        config.SLOW_MO = int(os.getenv("SLOW_MO", config.SLOW_MO))
        config.TIMEOUT = int(os.getenv("TIMEOUT", config.TIMEOUT))
        config.BROWSER = os.getenv("BROWSER", config.BROWSER)
        return config

# Global config instance
config = Config.from_env()
