"""
nxo.cc Python Starter Bot
https://nxoc.de  |  https://discord.gg/noxcc
"""

import logging

import discord
from discord import app_commands
from discord.ext import commands

import config
from utils.ui import card

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
log = logging.getLogger("nxo")

# Every file in cogs/ you want to load goes in here.
EXTENSIONS = (
    "cogs.general",
)


class NxoBot(commands.Bot):
    def __init__(self) -> None:
        # Only the default intents. Enable more (e.g. members, message_content)
        # only if you really need them – and turn them on in the Developer Portal too.
        intents = discord.Intents.default()

        super().__init__(
            command_prefix=commands.when_mentioned,
            intents=intents,
            help_command=None,
            # Never let the bot ping @everyone, roles or users by accident.
            allowed_mentions=discord.AllowedMentions.none(),
        )

    async def setup_hook(self) -> None:
        for extension in EXTENSIONS:
            await self.load_extension(extension)
            log.info("Loaded %s", extension)

        self.tree.error(self.on_app_command_error)

        # With GUILD_ID set, commands show up instantly on that one server.
        # Without it, they sync globally (can take a while the first time).
        if config.GUILD_ID:
            guild = discord.Object(id=config.GUILD_ID)
            self.tree.copy_global_to(guild=guild)
            synced = await self.tree.sync(guild=guild)
        else:
            synced = await self.tree.sync()
        log.info("Synced %d slash command(s)", len(synced))

    async def on_ready(self) -> None:
        log.info("Logged in as %s (ID: %s)", self.user, self.user.id)

    async def on_app_command_error(
        self,
        interaction: discord.Interaction,
        error: app_commands.AppCommandError,
    ) -> None:
        if isinstance(error, app_commands.CommandOnCooldown):
            message = f"Slow down – try again in **{error.retry_after:.1f}s**."
        elif isinstance(error, app_commands.MissingPermissions):
            message = "You don't have permission to use this command."
        elif isinstance(error, app_commands.NoPrivateMessage):
            message = "This command only works on a server."
        else:
            log.exception("Unhandled error in /%s", interaction.command.name if interaction.command else "?", exc_info=error)
            message = "Something went wrong. Please try again later."

        view = card("Error", message)
        if interaction.response.is_done():
            await interaction.followup.send(view=view, ephemeral=True)
        else:
            await interaction.response.send_message(view=view, ephemeral=True)


def main() -> None:
    if not config.TOKEN:
        raise SystemExit("DISCORD_TOKEN is missing. Copy .env.example to .env and add your bot token.")

    bot = NxoBot()
    bot.run(config.TOKEN, log_handler=None)


if __name__ == "__main__":
    main()
