import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    PROJECT_NAME: str = "Claim Extraction"
    VERSION: str = "0.1.0"
    # Add other configuration variables here

settings = Settings()
