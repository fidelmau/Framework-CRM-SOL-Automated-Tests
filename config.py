import os
from dotenv import load_dotenv

load_dotenv()

# Instagram Configuration
INSTAGRAM_ACCESS_TOKEN = os.getenv("INSTAGRAM_ACCESS_TOKEN")
INSTAGRAM_ACCOUNT_ID = os.getenv("INSTAGRAM_ACCOUNT_ID")

# Post Configuration
POST_TIME = os.getenv("POST_TIME", "09:00")
TIMEZONE = os.getenv("TIMEZONE", "UTC")

# Validation
if not INSTAGRAM_ACCESS_TOKEN:
    raise ValueError("INSTAGRAM_ACCESS_TOKEN not found in .env file")
if not INSTAGRAM_ACCOUNT_ID:
    raise ValueError("INSTAGRAM_ACCOUNT_ID not found in .env file")

if not INSTAGRAM_ACCESS_TOKEN or not INSTAGRAM_ACCOUNT_ID:
    raise ValueError("Instagram credentials not found in .env file")
