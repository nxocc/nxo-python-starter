import os

from dotenv import load_dotenv

load_dotenv()

# Your bot token – NEVER put it directly in the code or push it to GitHub.
TOKEN = os.getenv("DISCORD_TOKEN")

# Optional: your test server ID. Slash commands sync instantly there.
_guild_id = os.getenv("GUILD_ID", "").strip()
GUILD_ID = int(_guild_id) if _guild_id.isdigit() else None

# Accent colour of the message containers (hex).
ACCENT_COLOR = int(os.getenv("ACCENT_COLOR", "7C5CFF"), 16)

# Links shown in /info.
WEBSITE_URL = "https://nxoc.de"
DISCORD_URL = "https://discord.gg/noxcc"
