<div align="center">

# nxo.cc – Python Starter Bot

A clean, beginner-friendly Discord bot template in Python.
Slash commands, cogs and modern **Components V2** messages – no embeds.

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![discord.py](https://img.shields.io/badge/discord.py-2.6%2B-5865F2?style=flat-square&logo=discord&logoColor=white)](https://github.com/Rapptz/discord.py)
[![License](https://img.shields.io/badge/License-MIT-7C5CFF?style=flat-square)](LICENSE)

[Website](https://nxoc.de) · [Discord](https://discord.gg/noxcc)

</div>

---

## About

This is the first open-source project by **nxo.cc** – a community for people who build Discord bots or need help with them.
Use this repo as a starting point for your own bot: clone it, add your token, and start building.

## Features

- **Slash commands** – `/ping`, `/info`, `/userinfo`
- **Components V2** – clean container messages instead of embeds
- **Cog system** – every feature lives in its own file in `cogs/`
- **Secure by default** – token in `.env`, no accidental mass pings, minimal intents
- **Error handling** – cooldowns, permission errors and crashes are caught and answered cleanly
- **Instant command sync** – set a test server ID and your commands show up right away

## Requirements

- [Python 3.10+](https://www.python.org/downloads/)
- A Discord application from the [Developer Portal](https://discord.com/developers/applications)

## Setup

### 1. Create your bot

1. Open the [Discord Developer Portal](https://discord.com/developers/applications) and click **New Application**.
2. Go to **Bot** → **Reset Token** and copy your token. Keep it private.
3. Go to **OAuth2** → **URL Generator**, tick `bot` and `applications.commands`, then pick the permissions your bot needs.
4. Open the generated link and invite the bot to your server.

### 2. Clone and install

```bash
git clone https://github.com/nxocc/nxo-python-starter.git
cd nxo-python-starter

python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. Configure

Copy `.env.example` to `.env` and fill in your values:

```env
DISCORD_TOKEN=your-bot-token-here
GUILD_ID=123456789012345678
ACCENT_COLOR=7C5CFF
```

| Variable        | Required | Description                                                  |
| --------------- | -------- | ------------------------------------------------------------ |
| `DISCORD_TOKEN` | Yes      | Your bot token from the Developer Portal                     |
| `GUILD_ID`      | No       | Your test server ID – slash commands sync there instantly    |
| `ACCENT_COLOR`  | No       | Accent colour of the message containers (hex, without `#`)   |

### 4. Run

```bash
python bot.py
```

If everything works you'll see `Logged in as YourBot` in the console.

## Commands

| Command            | Description                          |
| ------------------ | ------------------------------------ |
| `/ping`            | Shows the bot's latency              |
| `/info`            | Information about the bot with links |
| `/userinfo [member]` | Account and server info of a member |

## Project structure

```
nxo-python-starter/
├── bot.py             # Entry point – starts the bot, loads cogs, syncs commands
├── config.py          # Loads settings from .env
├── cogs/
│   └── general.py     # /ping, /info, /userinfo
├── utils/
│   └── ui.py          # card() helper for Components V2 messages
├── .env.example       # Template for your .env
├── requirements.txt
└── LICENSE
```

## Adding your own command

Create a new file in `cogs/`, for example `cogs/hello.py`:

```python
import discord
from discord import app_commands
from discord.ext import commands

from utils.ui import card


class Hello(commands.Cog):
    def __init__(self, bot: commands.Bot) -> None:
        self.bot = bot

    @app_commands.command(name="hello", description="Say hello.")
    async def hello(self, interaction: discord.Interaction) -> None:
        await interaction.response.send_message(
            view=card("Hello!", f"Hey {interaction.user.mention}, welcome!")
        )


async def setup(bot: commands.Bot) -> None:
    await bot.add_cog(Hello(bot))
```

Then add it to `EXTENSIONS` in `bot.py`:

```python
EXTENSIONS = (
    "cogs.general",
    "cogs.hello",
)
```

Restart the bot – done.

## The `card()` helper

All messages are built with one small function in `utils/ui.py`:

```python
card(
    "Title",
    "Main text – **markdown** works",
    footer="small grey text",
    buttons=[("Website", "https://nxoc.de")],
    thumbnail="https://example.com/image.png",
)
```

Only `title` and `body` are required. It returns a `LayoutView` you pass as `view=` when sending a message.

## Security

- **Never** share your token or push your `.env` to GitHub – it's already in `.gitignore`.
- If your token ever leaks, reset it in the Developer Portal immediately.
- The bot uses only the default intents. Turn on extra intents (like `members` or `message_content`) only if you really need them.
- `allowed_mentions` is disabled globally, so the bot can't ping `@everyone` or roles by accident.

## Community

Need help or want to share what you built?

- Website: [nxoc.de](https://nxoc.de)
- Discord: [discord.gg/noxcc](https://discord.gg/noxcc)

## License

Released under the [MIT License](LICENSE) – free to use, change and share.
