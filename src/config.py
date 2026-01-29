import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
    
    @staticmethod
    def validate():
        if not Settings.DISCORD_TOKEN:
            raise ValueError("DISCORD_TOKEN not found in environment variables.")

settings = Settings()
